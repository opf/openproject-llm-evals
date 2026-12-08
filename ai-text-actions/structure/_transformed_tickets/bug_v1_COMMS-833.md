Trying out OpenProject 17.4 behind a relative URL like `/openproject` using this docker command:

```text
docker run --rm -e OPENPROJECT_HOST__NAME=localhost:9090 -e SECRET_KEY_BASE=42 -e OPENPROJECT_RAILS__RELATIVE__URL__ROOT=/openproject -e OPENPROJECT_HTTPS=false -p 9090:80 -it openproject/openproject:17.4
```

Logged in, opened the browser console network tab to check if any GET requests come back with 404, and used the document module to create a new document. The relative root url is not correctly applied—blocknote css can't be found, and the documents url does not contain the prefix. The correct relative root url (e.g. `/openproject`) should be respected.

<img class="op-uc-image op-uc-image_inline" src="/api/v3/attachments/921285/content"> <img class="op-uc-image op-uc-image_inline" src="/api/v3/attachments/921287/content">