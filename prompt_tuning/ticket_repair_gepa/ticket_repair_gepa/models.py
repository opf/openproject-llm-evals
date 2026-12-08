"""Model configuration loaded from YAML.

Example ``models.yaml``::

    models:
      task:
        model: hosted_vllm/Qwen/Qwen3-4B-Instruct-2507   # LiteLLM id; hosted_vllm/ = OpenAI-compatible vLLM
        api_base: http://gpu-box:8000/v1
        max_concurrency: 8
        strip_thinking: true
      judge:
        model: anthropic/claude-sonnet-4-6
        api_key_env: ANTHROPIC_API_KEY
      reflection:
        model: anthropic/claude-sonnet-4-6
        api_key_env: ANTHROPIC_API_KEY
        temperature: 1.0
      facts:            # optional, defaults to the judge settings
        ...

Roles ``task``, ``judge`` and ``reflection`` are required.
"""

from __future__ import annotations

import os
import re
import threading
from dataclasses import dataclass, field, fields
from pathlib import Path
from typing import Any

import yaml
from gepa.lm import LM

REQUIRED_ROLES = ("task", "judge", "reflection")
OPTIONAL_ROLES = ("facts",)
DEFAULT_TEMPERATURE = {"task": 0.0, "judge": 0.0, "facts": 0.0, "reflection": 1.0}

_THINK_BLOCK = re.compile(r"<think>.*?</think>", re.DOTALL)


class ModelConfigError(ValueError):
    pass


@dataclass
class ModelConfig:
    role: str
    model: str
    api_base: str | None = None
    api_key: str | None = None
    api_key_env: str | None = None
    temperature: float | None = None
    max_tokens: int | None = 4096
    timeout: float | None = None
    num_retries: int = 3
    max_concurrency: int | None = None
    strip_thinking: bool = False
    extra: dict[str, Any] = field(default_factory=dict)  # forwarded to litellm.completion

    def resolved_api_key(self) -> str | None:
        if self.api_key_env:
            value = os.environ.get(self.api_key_env)
            if not value:
                raise ModelConfigError(f"models.{self.role}: environment variable {self.api_key_env} is not set")
            return value
        return self.api_key

    def describe(self) -> str:
        where = f" at {self.api_base}" if self.api_base else ""
        return f"{self.role}: {self.model}{where} (temperature {self.temperature})"


_FIELD_TYPES: dict[str, tuple[type, ...]] = {
    "model": (str,), "api_base": (str,), "api_key": (str,), "api_key_env": (str,),
    "temperature": (int, float), "max_tokens": (int,), "timeout": (int, float), "num_retries": (int,),
    "max_concurrency": (int,), "strip_thinking": (bool,), "extra": (dict,),
}


def _parse_role(role: str, raw: Any) -> ModelConfig:
    if not isinstance(raw, dict):
        raise ModelConfigError(f"models.{role} must be a mapping")
    known = {f.name for f in fields(ModelConfig)} - {"role"}
    unknown = set(raw) - known
    if unknown:
        raise ModelConfigError(f"models.{role}: unknown key(s) {sorted(unknown)}; allowed: {sorted(known)}")
    if not isinstance(raw.get("model"), str) or not raw["model"].strip():
        raise ModelConfigError(f"models.{role}: 'model' (a LiteLLM model id) is required")
    for key, value in raw.items():
        if value is None:
            continue
        wrong_type = not isinstance(value, _FIELD_TYPES[key])
        bool_as_number = isinstance(value, bool) and key != "strip_thinking"
        if wrong_type or bool_as_number:
            raise ModelConfigError(f"models.{role}.{key}: unexpected value {value!r}")
    if raw.get("api_key") and raw.get("api_key_env"):
        raise ModelConfigError(f"models.{role}: set either api_key or api_key_env, not both")
    cfg = ModelConfig(role=role, **raw)
    if cfg.temperature is None:
        cfg.temperature = DEFAULT_TEMPERATURE[role]
    if cfg.max_concurrency is not None and cfg.max_concurrency < 1:
        raise ModelConfigError(f"models.{role}.max_concurrency must be at least 1")
    return cfg


def load_models(path: str | Path) -> dict[str, ModelConfig]:
    path = Path(path)
    try:
        raw = yaml.safe_load(path.read_text(encoding="utf-8"))
    except yaml.YAMLError as e:
        raise ModelConfigError(f"{path}: invalid YAML ({e})") from e
    models = raw.get("models") if isinstance(raw, dict) else None
    if not isinstance(models, dict):
        raise ModelConfigError(f"{path}: expected a top-level 'models' mapping")
    unknown = set(models) - set(REQUIRED_ROLES) - set(OPTIONAL_ROLES)
    if unknown:
        raise ModelConfigError(f"{path}: unknown role(s) {sorted(unknown)}")
    missing = [r for r in REQUIRED_ROLES if r not in models]
    if missing:
        raise ModelConfigError(f"{path}: missing role(s) {missing}")
    configs = {role: _parse_role(role, models[role]) for role in models}
    if "facts" not in configs:
        configs["facts"] = _parse_role("facts", {k: v for k, v in models["judge"].items() if k != "temperature"})
    return configs


def strip_thinking(text: str) -> str:
    """Remove <think>...</think> blocks, and anything before a lone closing tag."""
    text = _THINK_BLOCK.sub("", text)
    if "</think>" in text:
        text = text.rsplit("</think>", 1)[1]
    return text.strip()


class ChatModel:
    """Chat callable ``(messages) -> str`` built from a ModelConfig."""

    def __init__(self, cfg: ModelConfig):
        kwargs: dict[str, Any] = dict(cfg.extra)
        if cfg.api_base:
            kwargs["api_base"] = cfg.api_base
        key = cfg.resolved_api_key()
        if key:
            kwargs["api_key"] = key
        if cfg.timeout is not None:
            kwargs["timeout"] = cfg.timeout
        self.config = cfg
        self._lm = LM(cfg.model, temperature=cfg.temperature, max_tokens=cfg.max_tokens,
                      num_retries=cfg.num_retries, **kwargs)
        self._slots = threading.BoundedSemaphore(cfg.max_concurrency) if cfg.max_concurrency else None

    def __call__(self, messages: list[dict[str, str]]) -> str:
        if self._slots is None:
            out = self._lm(messages)
        else:
            with self._slots:
                out = self._lm(messages)
        out = out or ""
        return strip_thinking(out) if self.config.strip_thinking else out

    @property
    def total_cost(self) -> float:
        return self._lm.total_cost

    @property
    def tokens(self) -> tuple[int, int]:
        return self._lm.total_tokens_in, self._lm.total_tokens_out


def build_models(configs: dict[str, ModelConfig]) -> dict[str, ChatModel]:
    return {role: ChatModel(cfg) for role, cfg in configs.items()}
