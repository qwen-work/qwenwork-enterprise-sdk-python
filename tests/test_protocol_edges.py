import io
import json
import sys
import threading
import time
import unittest
from pathlib import Path
from unittest.mock import patch
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
from qwenwork_enterprise import QwenWorkAdmin, QwenWorkApp, RequestOptions, Cancellation, APIAbortError, APITimeoutError
import test_runtime

class ProtocolEdges(unittest.TestCase):
    setUp = test_runtime.Runtime.setUp
    tearDown = test_runtime.Runtime.tearDown
    reply = test_runtime.Runtime.reply

    def test_async_preserves_explicit_cancellation(self):
        import asyncio
        from qwenwork_enterprise import AsyncQwenWorkAdmin
        cancelled = Cancellation()
        cancelled.cancel()
        async def run():
            async with AsyncQwenWorkAdmin(self.base, 'key') as client:
                with self.assertRaises(APIAbortError):
                    await client.users.list(options=RequestOptions(cancellation=cancelled))
        asyncio.run(run())
        self.assertEqual(self.server.requests, [])

    def test_closed_client_rejects_without_network(self):
        client = QwenWorkAdmin(self.base, 'key')
        client.close()
        with self.assertRaises(APIAbortError):
            client.users.list()
        self.assertEqual(self.server.requests, [])

    def test_cancellation_interrupts_retry_backoff(self):
        self.reply(503, **{'retry-after': '5'})
        cancel = Cancellation()
        timer = threading.Timer(0.15, cancel.cancel)
        timer.start()
        started = time.monotonic()
        try:
            with self.assertRaises(APIAbortError):
                QwenWorkAdmin(self.base, 'key').users.list(options=RequestOptions(cancellation=cancel))
        finally:
            timer.cancel()
        self.assertLess(time.monotonic() - started, 2)
        self.assertEqual(len(self.server.requests), 1)

    def test_full_direct_upload_keeps_credentials_off_signed_put(self):
        self.reply(data={'session_id': 's1', 'upload_mode': 'single', 'status': 'pending', 'upload': {'url': 'https://storage.example/signed', 'headers': {'Content-Type': 'text/plain'}}})
        self.reply(data={'file': {'id': 'f1'}})
        app = QwenWorkApp(self.base, 'token')
        original = app._client._send
        uploads = []

        class Connection:
            sock = None

            def close(self):
                pass

        def send(url, method, headers, body, timeout):
            if url.startswith('https://storage.example/'):
                uploads.append((method, headers, body))
                response = io.BytesIO()
                response.status = 204
                return (Connection(), response)
            return original(url, method, headers, body, timeout)
        with patch.object(app._client, '_send', send):
            result = app.drive.upload_file(b'hello', '/hello.txt', options=RequestOptions(idempotency_key='upload-1'))
        self.assertEqual(result, {'id': 'f1'})
        self.assertEqual(uploads, [('PUT', {'Content-Type': 'text/plain'}, b'hello')])
        self.assertNotIn('idempotency-key', self.server.requests[1][2])

    def test_client_close_releases_stream(self):
        self.server.responses.append((200, b'event: agent.message\ndata: {}\n\n', {'content-type': 'text/event-stream'}))
        client = QwenWorkApp(self.base, 'token')
        stream = client.sessions.events.stream('s1')
        self.assertEqual(len(client._client._connections), 1)
        client.close()
        stream.close()
        self.assertEqual(client._client._connections, {})
