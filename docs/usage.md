# Python usage

Requires Python 3.11+. The package has no runtime dependencies.

```sh
python3 build_backend.py
python3 -m pip install dist/qwenwork_enterprise-0.1.0-py3-none-any.whl
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -v
```

```python
from qwenwork_enterprise import QwenWorkAdmin, QwenWorkApp, AsyncQwenWorkApp, RequestOptions

with QwenWorkAdmin("https://enterprise.example", api_key="YOUR_API_KEY") as admin:
    page = admin.users.list({"page": 1, "page_size": 20})
    print(page.data, page.request_id)

with QwenWorkApp("https://enterprise.example", access_token="USER_TOKEN") as app:
    for session in app.sessions.iterate({"limit": 20}):
        print(session["id"])
    result = app.sessions.retrieve("SESSION_ID")
    with app.sessions.events.stream("SESSION_ID") as events:
        for event in events:
            print(event["event"], event["data"])
        checkpoint = events.last_event_id
    file = app.drive.upload_file(b"hello", "/hello.txt", options=RequestOptions(idempotency_key="logical-upload-1"), mime_type="text/plain")

async def main():
    async with AsyncQwenWorkApp("https://enterprise.example", access_token="USER_TOKEN") as app:
        page = await app.sessions.list({"limit": 20})
        async for session in app.sessions.iterate():
            print(session["id"])
```

Methods follow the TypeScript resource hierarchy with snake_case names. Path arguments are positional; the optional params mapping follows the TypeScript body/query/grouped layout. All request options are keyword-only. Responses expose data/status/headers/request_id. Binary responses use bytes. Stream methods return a closeable EventStream. Use generated TypedDict models for static checking; wire dictionaries retain unknown response fields and explicit null.

Async clients use asyncio worker threads around the same native transport. Cancelling an asyncio task signals the request and closes an established response connection. Cancellation during DNS/connect/header acquisition is bounded by the configured transport timeout; token providers are synchronous callbacks and should return promptly.

