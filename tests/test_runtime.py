import json, sys, threading, time, unittest
from pathlib import Path
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
from qwenwork_enterprise import *
from qwenwork_enterprise.core import Client, OPERATIONS

class Handler(BaseHTTPRequestHandler):
    protocol_version = 'HTTP/1.1'

    def log_message(self, *args):
        pass

    def do_GET(self):
        self.handle_request()

    def do_POST(self):
        self.handle_request()

    def do_PATCH(self):
        self.handle_request()

    def do_DELETE(self):
        self.handle_request()

    def do_PUT(self):
        self.handle_request()

    def do_HEAD(self):
        self.handle_request()

    def handle_request(self):
        data = self.rfile.read(int(self.headers.get('content-length', 0)))
        self.server.requests.append((self.command, self.path, dict(self.headers), data))
        status, body, headers = self.server.responses.pop(0)
        self.send_response(status)
        for k, v in headers.items():
            self.send_header(k, v)
        self.send_header('Content-Length', str(len(body)))
        self.send_header('Connection', 'close')
        self.end_headers()
        if self.command != 'HEAD' and status != 204:
            self.wfile.write(body)
        self.close_connection = True

class Runtime(unittest.TestCase):

    def test_all_generated_methods_on_wire(self):
        from urllib.parse import quote, urlsplit
        import re, keyword
        cases = json.loads((Path(__file__).parent / 'cases.json').read_text())
        clients = {'app': QwenWorkApp(self.base, 'token'), 'admin': QwenWorkAdmin(self.base, 'key')}
        for case in cases:
            with self.subTest(operation=case['id']):
                op = OPERATIONS[case['id']]
                method = clients[case['plane']]
                for part in case['resource'].split('.'):
                    name = re.sub('([a-z0-9])([A-Z])', '\\1_\\2', part)
                    name = name.lower()
                    method = getattr(method, name + '_' if keyword.iskeyword(name) else name)
                if case['stream']:
                    payload = b'event: agent.message\ndata: {}\n\n' if case['managed'] else b'event: done\ndata: {}\n\n'
                    self.server.responses.append((200, payload, {'content-type': 'text/event-stream'}))
                else:
                    self.reply(case['status'], case['response'])
                args = [case['path'][p] for p in op['pathParams']]
                parts = {k: case.get(k) for k in ['body', 'query', 'headers']}
                if op['mode'] != 'none':
                    args.append(parts if op['mode'] == 'grouped' else parts[op['mode']])
                result = method(*args, options=RequestOptions(idempotency_key='test-key' if case['idempotency'] == 'required' else None, max_retries=0))
                if case['stream']:
                    list(result)
                sent = self.server.requests[-1]
                expected = case['route']
                for k, v in case['path'].items():
                    expected = expected.replace('{' + k + '}', quote(v, safe=''))
                self.assertEqual(sent[0], case['method'])
                self.assertEqual(urlsplit(sent[1]).path, expected)

    def test_completed_upload_and_async(self):
        self.reply(data={'session_id': 's1', 'upload_mode': 'single', 'status': 'completed'})
        self.reply(data={'file': {'id': 'f1'}})
        file = QwenWorkApp(self.base, 'token').drive.upload_file(b'hello', '/hello.txt', options=RequestOptions(idempotency_key='upload-1'))
        self.assertEqual(file['id'], 'f1')
        self.assertNotIn('idempotency-key', self.server.requests[-1][2])
        self.reply(data={})
        import asyncio

        async def check():
            async with AsyncQwenWorkAdmin(self.base, 'key') as admin:
                self.assertEqual((await admin.users.list()).data, {})
        asyncio.run(check())

    def test_cancelled_before_send_and_truncated_stream(self):
        token = Cancellation()
        token.cancel()
        with self.assertRaises(APIAbortError):
            QwenWorkAdmin(self.base, 'key').users.list(options=RequestOptions(cancellation=token))
        self.assertEqual(self.server.requests, [])
        self.server.responses.append((200, b': incomplete comment', {'content-type': 'text/event-stream'}))
        op = next((o for o in OPERATIONS.values() if o.get('streamProtocol') == 'managed'))
        stream = Client(self.base, 'token', plane='app').request(op['operationId'], {p: 'id' for p in op['pathParams']}, {})
        with self.assertRaises(StreamError):
            list(stream)

    def setUp(self):
        self.server = ThreadingHTTPServer(('127.0.0.1', 0), Handler)
        self.server.requests = []
        self.server.responses = []
        self.thread = threading.Thread(target=self.server.serve_forever, daemon=True)
        self.thread.start()
        self.base = 'http://127.0.0.1:' + str(self.server.server_port)

    def tearDown(self):
        self.server.shutdown()
        self.server.server_close()
        self.thread.join()

    def reply(self, status=200, data=None, **headers):
        self.server.responses.append((status, json.dumps(data if data is not None else {}).encode(), {'content-type': 'application/json', **headers}))

    def test_generated_surface_and_models(self):
        clients = {'app': QwenWorkApp(self.base, 'token'), 'admin': QwenWorkAdmin(self.base, 'key')}
        from qwenwork_enterprise.core import _scalar
        from qwenwork_enterprise.api import models
        for op in OPERATIONS.values():
            target = clients[op['plane']]
            import re, keyword
            for part in op['resource'].split('.'):
                p = re.sub('([a-z0-9])([A-Z])', '\\1_\\2', part)
                p = p + '_' if keyword.iskeyword(p) else p
                target = getattr(target, p)
            self.assertTrue(callable(target))

    def test_auth_and_error(self):
        self.reply(403, {'error': {'type': 'forbidden'}}, **{'request-id': 'r1'})
        with self.assertRaises(PermissionDeniedError) as e:
            QwenWorkAdmin(self.base, 'secret').users.list({'page': 1, 'page_size': 1})
        self.assertEqual(e.exception.code, 'forbidden')
        self.assertEqual(e.exception.request_id, 'r1')
        self.assertEqual(len(self.server.requests), 1)
        self.assertEqual(self.server.requests[0][2]['authorization'], 'Bearer secret')

    def test_get_retries_write_does_not(self):
        self.reply(503)
        self.reply(data={'items': [], 'total': 0})
        QwenWorkAdmin(self.base, 'key').users.list()
        self.assertEqual(len(self.server.requests), 2)
        self.reply(503)
        with self.assertRaises(APIError):
            QwenWorkApp(self.base, 'token').sessions.create({})
        self.assertEqual(len(self.server.requests), 3)

    def test_optional_query_preserves_body_and_resource_alias(self):
        admin = QwenWorkAdmin(self.base, 'key')
        self.assertIs(admin.resolved_user_quota_queries, admin.resolved_User_Quota_Queries)
        body = {'user_ids': ['user']}
        self.reply()
        admin.resolved_user_quota_queries.create(body)
        self.reply()
        admin.resolved_user_quota_queries.create({'query': {'quota_domain': 'all'}, 'body': body})
        first, second = self.server.requests
        self.assertEqual(second[1], first[1] + '?quota_domain=all')
        self.assertEqual([json.loads(r[3]) for r in (first, second)], [body, body])

    def test_manual_run_retries_with_same_key(self):
        key = '1cda3dd7-2aee-4d48-b881-9f02658cc103'
        self.reply(503)
        self.reply(data={'id': 'run'})
        result = QwenWorkApp(self.base, 'token').deployments.run('dep', options=RequestOptions(idempotency_key=key))
        self.assertEqual(result.data['id'], 'run')
        self.assertEqual([r[2]['idempotency-key'] for r in self.server.requests], [key, key])
        for r in self.server.requests:
            self.assertEqual(r[2]['anthropic-version'], '2026-10-21')

    def test_managed_headers_path_and_null(self):
        self.reply(data={})
        QwenWorkApp(self.base, 'token').sessions.update('a/b', {'metadata': None})
        req = self.server.requests[-1]
        self.assertIn('a%2Fb', req[1])
        self.assertEqual(json.loads(req[3]), {'metadata': None})
        self.assertEqual(req[2]['anthropic-version'], '2026-10-21')

    def test_managed_pagination(self):
        self.reply(data={'data': [{'id': 'a'}], 'has_more': True, 'next_page': 'opaque'})
        self.reply(data={'data': [{'id': 'b'}], 'has_more': False, 'next_page': None})
        op = next((o for o in OPERATIONS.values() if o['plane'] == 'app' and o['resource'] == 'sessions.list'))
        items = op['pagination']['items']
        self.server.responses = []
        self.reply(data={items: [{'id': 'a'}], 'has_more': True, 'next_page': 'opaque'})
        self.reply(data={items: [{'id': 'b'}], 'has_more': False, 'next_page': None})
        self.assertEqual([x['id'] for x in QwenWorkApp(self.base, 'token').sessions.iterate()], ['a', 'b'])
        self.assertIn('page=opaque', self.server.requests[1][1])

    def test_stream_checkpoints_and_terminal(self):
        self.server.responses.append((200, b'id: batch-1\n\nevent: agent.message\ndata: {"text":"ok"}\n\n', {'content-type': 'text/event-stream'}))
        op = next((o for o in OPERATIONS.values() if o.get('streamProtocol') == 'managed'))
        stream = Client(self.base, 'token', plane='app').request(op['operationId'], {p: 'id' for p in op['pathParams']}, {}, RequestOptions())
        self.assertEqual(len(list(stream)), 1)
        self.assertEqual(stream.last_event_id, 'batch-1')
        self.server.responses.append((200, b'event: session_event\ndata: {}\n\n', {'content-type': 'text/event-stream'}))
        op = next((o for o in OPERATIONS.values() if o['stream'] and o.get('streamProtocol') != 'managed'))
        with self.assertRaises(StreamError):
            list(Client(self.base, 'token', plane='app').request(op['operationId'], {p: 'id' for p in op['pathParams']}, {}, RequestOptions()))

    def test_invalid_input_before_network(self):
        admin = QwenWorkAdmin(self.base, 'key')
        with self.assertRaises(ValueError):
            admin.users.list({'not_a_query': 1})
        with self.assertRaises(ValueError):
            QwenWorkApp(self.base, 'token').sessions.retrieve('..')
        self.assertEqual(self.server.requests, [])
if __name__ == '__main__':
    unittest.main()
