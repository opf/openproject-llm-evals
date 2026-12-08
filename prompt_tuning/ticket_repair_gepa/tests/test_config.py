import json
import os
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer

import pytest

os.environ.setdefault("LITELLM_LOCAL_MODEL_COST_MAP", "True")

from ticket_repair_gepa.models import ChatModel, ModelConfigError, load_models, strip_thinking  # noqa: E402
from ticket_repair_gepa.templating import PromptTemplate  # noqa: E402


# ---- YAML prompts ------------------------------------------------------------------

def test_yaml_prompt_roundtrip(tmp_path):
    path = tmp_path / "p.yaml"
    path.write_text(
        "messages:\n"
        "  - role: system\n"
        "    frozen: true\n"
        "    content: |\n"
        "      Line one.\n"
        "      Line two: with a colon.\n"
        "  - role: user\n"
        "    content: |\n"
        "      Notes:\n"
        "      {{eroded}}\n"
    )
    p = PromptTemplate.load(path)
    assert p.component_names() == ["1:user"]
    assert p.messages[0].content == "Line one.\nLine two: with a colon.\n"
    out = tmp_path / "best.yaml"
    p.save(out, {"1:user": "Improved notes:\n{{eroded}}\n"})
    again = PromptTemplate.load(out)
    assert again.messages[0].frozen and again.messages[1].content == "Improved notes:\n{{eroded}}\n"
    assert "content: |" in out.read_text()


def test_bare_list_prompt(tmp_path):
    path = tmp_path / "p.yaml"
    path.write_text("- role: user\n  content: hi {{eroded}}\n")
    assert PromptTemplate.load(path).slots() == {"eroded"}


# ---- model config ------------------------------------------------------------------

BASE = """
models:
  task: {model: hosted_vllm/small, api_base: "http://localhost:1/v1"}
  judge: {model: openai/big, api_key_env: TEST_JUDGE_KEY, max_tokens: 8000}
  reflection: {model: openai/big}
"""


def write(tmp_path, text):
    path = tmp_path / "models.yaml"
    path.write_text(text)
    return path


def test_defaults_and_facts_fallback(tmp_path):
    cfgs = load_models(write(tmp_path, BASE))
    assert cfgs["task"].temperature == 0.0 and cfgs["reflection"].temperature == 1.0
    assert cfgs["facts"].model == "openai/big" and cfgs["facts"].max_tokens == 8000


@pytest.mark.parametrize("text, message", [
    ("models:\n  task: {model: a}\n  judge: {model: b}\n", "missing role"),
    (BASE + "  critic: {model: c}\n", "unknown role"),
    (BASE.replace("max_tokens: 8000", "max_token: 8000"), "unknown key"),
    (BASE.replace("max_tokens: 8000", "max_tokens: lots"), "unexpected value"),
    (BASE.replace("api_key_env: TEST_JUDGE_KEY", "api_key_env: X, api_key: y"), "not both"),
    (BASE.replace("model: openai/big}", "temperature: 1}", 1), "'model'"),
])
def test_invalid_configs(tmp_path, text, message):
    with pytest.raises(ModelConfigError, match=message):
        load_models(write(tmp_path, text))


def test_missing_env_key(tmp_path, monkeypatch):
    monkeypatch.delenv("TEST_JUDGE_KEY", raising=False)
    cfgs = load_models(write(tmp_path, BASE))
    with pytest.raises(ModelConfigError, match="TEST_JUDGE_KEY"):
        ChatModel(cfgs["judge"])


def test_strip_thinking():
    assert strip_thinking("<think>hmm\nok</think>\n# Ticket") == "# Ticket"
    assert strip_thinking("reasoning without opener</think># Ticket") == "# Ticket"
    assert strip_thinking("# Ticket") == "# Ticket"


# ---- a local OpenAI-compatible server standing in for vLLM -------------------------

class _FakeVLLM(BaseHTTPRequestHandler):
    requests: list = []

    def do_POST(self):
        body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        _FakeVLLM.requests.append({"path": self.path, "auth": self.headers.get("Authorization"), "body": body})
        reply = {
            "id": "x", "object": "chat.completion", "created": 0, "model": body["model"],
            "choices": [{"index": 0, "finish_reason": "stop",
                         "message": {"role": "assistant", "content": "<think>plan</think>\n# Repaired"}}],
            "usage": {"prompt_tokens": 10, "completion_tokens": 3, "total_tokens": 13},
        }
        data = json.dumps(reply).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def log_message(self, *args):
        pass


def test_vllm_endpoint_is_used(tmp_path, monkeypatch):
    server = HTTPServer(("127.0.0.1", 0), _FakeVLLM)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    monkeypatch.setenv("TEST_VLLM_KEY", "secret-123")
    try:
        cfgs = load_models(write(tmp_path, f"""
models:
  task:
    model: hosted_vllm/Qwen/Qwen3-4B
    api_base: http://127.0.0.1:{server.server_port}/v1
    api_key_env: TEST_VLLM_KEY
    temperature: 0.2
    max_tokens: 512
    max_concurrency: 2
    strip_thinking: true
    num_retries: 0
    extra:
      extra_body:
        chat_template_kwargs: {{enable_thinking: false}}
  judge: {{model: openai/big}}
  reflection: {{model: openai/big}}
"""))
        lm = ChatModel(cfgs["task"])
        assert lm([{"role": "user", "content": "hi"}]) == "# Repaired"
    finally:
        server.shutdown()
    req = _FakeVLLM.requests[-1]
    assert req["path"] == "/v1/chat/completions"
    assert req["auth"] == "Bearer secret-123"
    assert req["body"]["model"] == "Qwen/Qwen3-4B"
    assert req["body"]["temperature"] == 0.2 and req["body"]["max_tokens"] == 512
    assert req["body"]["chat_template_kwargs"] == {"enable_thinking": False}
    assert lm.tokens == (10, 3)
