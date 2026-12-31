"""Native HTTP transport and protocol helpers. Timeouts are in seconds."""
from __future__ import annotations
import asyncio, email.utils, http.client, importlib.resources, json, math, random, re, socket, time, threading
from dataclasses import dataclass, field
from typing import Any, Callable, Generic, TypeVar
from urllib.parse import urlsplit, quote, urlencode
T = TypeVar('T')
OPERATIONS = json.loads(importlib.resources.files(__package__).joinpath('operations.json').read_text())

class APIError(Exception):

    def __init__(self, message, *, status=None, body=None, headers=None, request_id=None, code=None):
        super().__init__(message)
        self.status, self.body, self.headers, self.request_id = (status, body, headers or {}, request_id)
        obj = body if isinstance(body, dict) else {}
        nested = obj.get('error', {})
        nested = nested if isinstance(nested, dict) else {}
        self.code = code or obj.get('code', nested.get('code', nested.get('type')))
        self.details = obj.get('details', obj.get('detail', nested.get('details')))

class AuthenticationError(APIError):
    pass

class PermissionDeniedError(APIError):
    pass

class NotFoundError(APIError):
    pass

class ConflictError(APIError):
    pass

class RateLimitError(APIError):
    pass

class APIConnectionError(APIError):
    pass

class APITimeoutError(APIError):
    pass

class APIAbortError(APIError):
    pass

class APIProtocolError(APIError):
    pass

class StreamError(APIError):
    pass

class UploadError(APIError):

    def __init__(self, stage, session_id):
        super().__init__('File upload failed during ' + stage)
        self.stage, self.upload_session_id = (stage, session_id)

class Cancellation:

    def __init__(self):
        self._event = threading.Event()
        self._callbacks = []
        self._lock = threading.Lock()

    def cancel(self):
        with self._lock:
            self._event.set()
            callbacks = list(self._callbacks)
        for callback in callbacks:
            callback()

    def add(self, callback):
        with self._lock:
            self._callbacks.append(callback)
            cancelled = self._event.is_set()
        if cancelled:
            callback()
        return lambda: self._remove(callback)

    def _remove(self, callback):
        with self._lock:
            if callback in self._callbacks:
                self._callbacks.remove(callback)

    def check(self):
        if self._event.is_set():
            raise APIAbortError('Request cancelled')

    def wait(self, timeout):
        self._event.wait(timeout)
        self.check()

@dataclass
class RequestOptions:
    timeout: float | None = None
    max_retries: int | None = None
    idempotency_key: str | None = None
    request_id: str | None = None
    last_event_id: str | None = None
    idle_timeout: float = 120
    cancellation: Cancellation | None = None

@dataclass
class Response(Generic[T]):
    data: T
    status: int
    headers: dict[str, str]
    request_id: str | None = None

    def __getitem__(self, key):
        return self.data[key]

def _token(value):
    if not isinstance(value, str) or not value.strip() or '\r' in value or ('\n' in value):
        raise ValueError('Invalid credential or header value')
    return value

def _positive(x):
    if not isinstance(x, (int, float)) or not math.isfinite(x) or x <= 0:
        raise ValueError('Timeout must be positive')
    return x

def _scalar(x):
    if isinstance(x, bool):
        return str(x).lower()
    if x is None:
        raise ValueError('Null query parameter')
    if isinstance(x, (dict, list, tuple)):
        raise ValueError('Expected scalar query value')
    return str(x)

def _disconnect(conn, response=None):
    sock = conn.sock or getattr(getattr(getattr(response, 'fp', None), 'raw', None), '_sock', None)
    if sock:
        try:
            sock.shutdown(socket.SHUT_RDWR)
        except OSError:
            pass
    conn.close()

def _at(x, path):
    for k in path.split('.'):
        x = x.get(k) if isinstance(x, dict) else None
    return x

class Client:

    def __init__(self, base_url, credential=None, *, plane, token_provider=None, timeout=30, max_retries=2, on_request=None):
        u = urlsplit(base_url)
        if not u.hostname or u.username or u.password or u.query or u.fragment or (u.path not in ('', '/')) or (u.scheme != 'https' and (not (u.scheme == 'http' and u.hostname in ('localhost', '127.0.0.1', '::1')))):
            raise ValueError('base_url must be an HTTPS origin (HTTP loopback allowed)')
        if (credential is None) == (token_provider is None):
            raise ValueError('Exactly one credential or token_provider required')
        if credential is not None:
            _token(credential)
        if plane == 'admin' and token_provider:
            raise ValueError('Admin requires api_key')
        if not isinstance(max_retries, int) or max_retries < 0:
            raise ValueError('Invalid max_retries')
        self.base_url, self.plane, self.credential, self.provider = (base_url.rstrip('/'), plane, credential, token_provider)
        self.timeout, self.max_retries, self.on_request = (_positive(timeout), max_retries, on_request)
        self._connections = {}
        self._lock = threading.Lock()
        self._closed = False

    def close(self):
        with self._lock:
            self._closed = True
            connections = list(self._connections.items())
        for conn, response in connections:
            _disconnect(conn, response)

    def _release(self, conn):
        with self._lock:
            self._connections.pop(conn, None)
        conn.close()

    def _send(self, url, method, headers, body, timeout):
        u = urlsplit(url)
        c = (http.client.HTTPSConnection if u.scheme == 'https' else http.client.HTTPConnection)(u.hostname, u.port, timeout=timeout)
        with self._lock:
            if self._closed:
                raise APIAbortError('Client is closed')
            self._connections[c] = None
        try:
            c.request(method, u.path + ('?' + u.query if u.query else ''), body, headers)
            response = c.getresponse()
            with self._lock:
                if self._closed:
                    raise APIAbortError('Client is closed')
                self._connections[c] = response
            return (c, response)
        except BaseException:
            self._release(c)
            raise

    def request(self, operation, path=None, params=None, options=None):
        op = OPERATIONS[operation]
        opts = options or RequestOptions()
        if op['plane'] != self.plane:
            raise ValueError('Credential plane mismatch')
        if op['required'] and params is None:
            raise ValueError('Request parameters required')
        # Connector writes and quota queries gained optional query parameters.
        # Preserve callers that pass the body directly.
        if op.get('previousInput') == 'body' and not ('body' in params or 'query' in params):
            inp = {'body': params}
        else:
            inp = (dict(params) if op['mode'] == 'grouped' else {op['mode']: params}) if params is not None else {}
        return self._request(op, path or {}, inp, opts)

    def _request(self, op, path, inp, opts):
        if opts.cancellation:
            opts.cancellation.check()
        timeout = _positive(opts.timeout if opts.timeout is not None else self.timeout)
        end = time.monotonic() + timeout
        retries = self.max_retries if opts.max_retries is None else opts.max_retries
        if not isinstance(retries, int) or retries < 0:
            raise ValueError('Invalid max_retries')
        idem = opts.idempotency_key
        if op['idempotency'] == 'required' and (not idem):
            raise ValueError('idempotency_key required')
        if op['idempotency'] == 'none' and idem is not None:
            raise ValueError('Operation does not support idempotency_key')
        if idem is not None:
            _token(idem)
        route = op['path']
        for k in op['pathParams']:
            v = path.get(k)
            if v is None or str(v) in ('', '.', '..'):
                raise ValueError('Invalid path parameter ' + k)
            route = route.replace('{' + k + '}', quote(str(v), safe=''))
        query = inp.get('query') or {}
        spec = {p['name']: p for p in op['query']}
        pairs = []
        for k, v in query.items():
            if k not in spec:
                raise ValueError('Unknown query parameter ' + k)
            p = spec[k]
            if isinstance(v, list):
                pairs.extend(((k, _scalar(i)) for i in v)) if p['explode'] else pairs.append((k, {'spaceDelimited': ' ', 'pipeDelimited': '|'}.get(p['style'], ',').join(map(_scalar, v))))
            elif isinstance(v, dict):
                if p['style'] == 'deepObject' or p['explode']:
                    pairs.extend(((k + '[' + a + ']' if p['style'] == 'deepObject' else a, _scalar(b)) for a, b in v.items()))
                else:
                    pairs.append((k, ','.join((_scalar(z) for pair in v.items() for z in pair))))
            else:
                pairs.append((k, _scalar(v)))
        for k, p in spec.items():
            if p['required'] and k not in query:
                raise ValueError('Missing query parameter ' + k)
        headers = dict(op.get('defaultHeaders', {}))
        allowed = {p['name'].lower(): p for p in op['headers']}
        for k, v in (inp.get('headers') or {}).items():
            if k.lower() not in allowed:
                raise ValueError('Unsupported header ' + k)
            headers[k.lower()] = _token(str(v))
        for k, p in allowed.items():
            if p['required'] and k not in headers:
                raise ValueError('Missing header ' + k)
        headers['accept'] = 'text/event-stream' if op['stream'] else ', '.join(op['media']) or '*/*'
        if idem:
            headers['idempotency-key'] = idem
        if opts.request_id:
            headers['x-request-id'] = _token(opts.request_id)
        if op['stream']:
            _positive(opts.idle_timeout)
            if opts.last_event_id is not None:
                _token(opts.last_event_id)
                if op.get('streamProtocol') != 'managed':
                    if not re.fullmatch('\\d+', opts.last_event_id):
                        raise ValueError('Native checkpoint must be decimal')
                    if 'cursor' in query and int(query['cursor']) != int(opts.last_event_id):
                        raise ValueError('cursor and last_event_id disagree')
                headers['last-event-id'] = opts.last_event_id
        body = inp.get('body')
        media = op.get('bodyMedia', '')
        if op['bodyRequired'] and 'body' not in inp:
            raise ValueError('Request body required')
        if body is not None:
            if 'json' in media:
                body = json.dumps(body, allow_nan=False, separators=(',', ':')).encode()
                headers['content-type'] = media
            elif media == 'multipart/form-data':
                body, headers['content-type'] = multipart(body)
            elif isinstance(body, str):
                body = body.encode()
                headers['content-type'] = media
            elif isinstance(body, bytes):
                headers['content-type'] = media
            else:
                raise ValueError('Unsupported request body')
        headers['authorization'] = 'Bearer ' + _token(self.provider() if self.provider else self.credential)
        url = self.base_url + route + ('?' + urlencode(pairs) if pairs else '')
        can_retry = op['retry'] and (op['idempotency'] != 'optional' or idem or op['method'] in ('GET', 'HEAD'))
        for attempt in range(retries + 1):
            c = r = None
            started = time.monotonic()
            h = {}
            status = None
            handed = False
            timer = None
            unregister = None
            try:
                if opts.cancellation:
                    opts.cancellation.check()
                if started >= end:
                    raise APITimeoutError('Request deadline exceeded')
                c, r = self._send(url, op['method'], headers, body, end - started)

                def disconnect():
                    _disconnect(c, r)
                timer = threading.Timer(max(0.001, end - time.monotonic()), disconnect)
                timer.daemon = True
                timer.start()
                if opts.cancellation:
                    unregister = opts.cancellation.add(disconnect)
                    opts.cancellation.check()
                status = r.status
                h = {k.lower(): v for k, v in r.getheaders()}
                rid = h.get('x-request-id') or h.get('request-id')
                if op['redirect'] and 300 <= status < 400:
                    return Response(r.read(), status, h, rid)
                if not 200 <= status < 300:
                    raw = r.read()
                    try:
                        data = json.loads(raw)
                    except ValueError:
                        data = raw.decode(errors='replace')
                    cls = {401: AuthenticationError, 403: PermissionDeniedError, 404: NotFoundError, 409: ConflictError, 429: RateLimitError}.get(status, APIError)
                    raise cls(f'API request failed (HTTP {status})', status=status, body=data, headers=h, request_id=rid or (data.get('request_id') if isinstance(data, dict) else None))
                if op['stream']:
                    if not h.get('content-type', '').lower().startswith('text/event-stream'):
                        raise APIProtocolError('Expected event stream')
                    sock = c.sock or getattr(getattr(getattr(r, 'fp', None), 'raw', None), '_sock', None)
                    if sock:
                        sock.settimeout(opts.idle_timeout)
                    timer.cancel()
                    handed = True

                    def cleanup():
                        if unregister:
                            unregister()
                        self._release(c)
                    return EventStream(c, r, op.get('streamProtocol') == 'managed', query.get('page', opts.last_event_id), rid, cleanup, opts.cancellation)
                if status == 204 or op['method'] == 'HEAD':
                    return Response(None, status, h, rid)
                raw = r.read()
                if any(('json' not in m for m in op['media'])):
                    return Response(raw, status, h, rid)
                if not re.search('(application/json|\\+json)(;|$)', h.get('content-type', ''), re.I):
                    raise APIProtocolError('Expected JSON response')
                try:
                    data = json.loads(raw)
                except ValueError as e:
                    raise APIProtocolError('Invalid JSON response') from e
                return Response(data, status, h, rid)
            except (socket.timeout, TimeoutError) as e:
                raise APITimeoutError('Request timeout') from e
            except (OSError, http.client.HTTPException) as e:
                failure = APIConnectionError('API connection failed')
                failure.__cause__ = e
            except APIError as e:
                if not isinstance(e, APIConnectionError) and e.status not in (408, 429, 502, 503, 504):
                    raise
                failure = e
            finally:
                if timer:
                    timer.cancel()
                if unregister and (not handed):
                    unregister()
                if c and (not handed):
                    self._release(c)
                if opts.cancellation:
                    opts.cancellation.check()
                if not handed and time.monotonic() >= end:
                    raise APITimeoutError('Request deadline exceeded')
                if self.on_request:
                    try:
                        self.on_request(dict(operation=op['operationId'], method=op['method'], route=op['path'], status=status, attempt=attempt + 1, duration_ms=(time.monotonic() - started) * 1000))
                    except Exception:
                        pass
            if not can_retry or attempt >= retries:
                raise failure
            wait = random.random() * min(0.5 * 2 ** attempt, 8)
            if 'retry-after' in h:
                try:
                    delay = float(h['retry-after'])
                except ValueError:
                    try:
                        delay = email.utils.parsedate_to_datetime(h['retry-after']).timestamp() - time.time()
                    except (ValueError, TypeError):
                        delay = 0
                wait = max(wait, delay)
            if wait >= end - time.monotonic():
                raise failure
            if opts.cancellation:
                opts.cancellation.wait(wait)
            else:
                time.sleep(wait)

    def iterate(self, operation, path, params, options):
        op = OPERATIONS[operation]
        p = dict(op['pagination'])
        params = dict(params or {})
        group = op['mode'] == 'grouped'
        q = dict(params.get('query', {}) if group else params)
        alt = p.get('pageAlternative')
        if alt and any((k in q for k in (alt['page'], alt['size']))):
            p = {'kind': 'page', 'items': p['items'], **alt}
        seen = set()
        while True:
            key = p.get('cursor') or p.get('offset') or p.get('page')
            pos = q.get(key, 0 if p['kind'] == 'offset' else 1 if p['kind'] == 'page' else None)
            if str(pos) in seen:
                raise APIProtocolError('Pagination did not advance')
            seen.add(str(pos))
            data = self.request(operation, path, {**params, 'query': dict(q)} if group else dict(q), options).data
            items = _at(data, p['items'])
            items = [] if items is None else items
            if not isinstance(items, list):
                raise APIProtocolError('Expected page items')
            yield from items
            if p['kind'] == 'cursor':
                if p.get('hasMore'):
                    more = _at(data, p['hasMore'])
                    if not isinstance(more, bool):
                        raise APIProtocolError('Missing has_more')
                    if not more:
                        return
                nxt = _at(data, p['next'])
                if nxt in (None, ''):
                    if p.get('hasMore'):
                        raise APIProtocolError('Missing continuation cursor')
                    return
                q[key] = nxt
            else:
                total = _at(data, p['total']) if p.get('total') else None
                if p.get('total') and (not isinstance(total, (int, float)) or total < 0):
                    raise APIProtocolError('Missing total')
                size = q.get(p['size'], _at(data, p.get('responseSize', p['size']))) or len(items)
                offset = pos if p['kind'] == 'offset' else (pos - 1) * size
                if not items or (total is not None and offset + len(items) >= total) or (total is None and len(items) < size):
                    return
                q[key] = offset + len(items) if p['kind'] == 'offset' else pos + 1

@dataclass
class FilePart:
    content: bytes
    filename: str = 'file'
    content_type: str = 'application/octet-stream'

def multipart(values):
    import uuid
    boundary = 'qwe' + uuid.uuid4().hex
    chunks = []
    for k, value in values.items():
        for v in value if isinstance(value, list) else [value]:
            if re.search('[\r\n"]', k):
                raise ValueError('Invalid multipart field')
            h = f'--{boundary}\r\nContent-Disposition: form-data; name="{k}"'
            if isinstance(v, FilePart):
                if re.search('[\r\n"]', v.filename):
                    raise ValueError('Invalid filename')
                h += f'; filename="{v.filename}"\r\nContent-Type: {_token(v.content_type)}'
                b = v.content
            else:
                b = (json.dumps(v) if isinstance(v, (dict, list)) else _scalar(v)).encode()
            chunks.extend([h.encode() + b'\r\n\r\n', b, b'\r\n'])
    return (b''.join(chunks) + f'--{boundary}--\r\n'.encode(), 'multipart/form-data; boundary=' + boundary)

class EventStream:

    def __init__(self, conn, response, managed, last_event_id, request_id, cleanup=None, cancellation=None):
        self._conn, self._response, self.managed = (conn, response, managed)
        self.last_event_id, self.request_id = (last_event_id, request_id)
        self._used = False
        self._cleanup = cleanup
        self._cancellation = cancellation

    def close(self):
        _disconnect(self._conn, self._response)
        if self._cleanup:
            self._cleanup()
            self._cleanup = None
        self._response.close()
        self._conn.close()

    def __enter__(self):
        return self

    def __exit__(self, *args):
        self.close()

    def __iter__(self):
        if self._used:
            raise ValueError('Stream has one consumer')
        self._used = True
        data = []
        event = ''
        ident = None
        retry = None
        done = False
        known = {'user.message', 'user.interrupt', 'user.custom_tool_result', 'agent.custom_tool_use', 'agent.message', 'agent.thinking', 'agent.tool_use', 'agent.tool_result', 'session.status_idle', 'session.error', 'error'} if self.managed else {'session_event', 'session_status', 'content_blocked', 'done', 'error'}
        import io
        reader = io.TextIOWrapper(self._response, encoding='utf-8', errors='strict', newline=None)
        try:
            for raw in reader:
                if not raw.endswith('\n'):
                    raise StreamError('Event stream ended in an incomplete line')
                line = raw.rstrip('\n')
                if line == '':
                    if not data:
                        if self.managed and ident is not None:
                            self.last_event_id = ident
                        event = ''
                        ident = None
                        retry = None
                        continue
                    name = event or 'message'
                    text = '\n'.join(data)
                    try:
                        parsed = json.loads(text)
                    except ValueError:
                        if name in known:
                            raise APIProtocolError('Invalid known SSE JSON')
                        parsed = text
                    if name in known and (not isinstance(parsed, dict)):
                        raise APIProtocolError('Expected SSE object')
                    if ident is not None:
                        self.last_event_id = ident
                    if name == 'error':
                        raise StreamError('Event subscription failed', body=parsed, request_id=self.request_id)
                    frame = dict(kind='known' if name in known else 'unknown', event=name, data=parsed, raw_data=text, id=ident, retry=retry)
                    data = []
                    event = ''
                    ident = None
                    retry = None
                    yield frame
                    if not self.managed and name == 'done':
                        done = True
                        return
                elif not line.startswith(':'):
                    field, sep, value = line.partition(':')
                    value = value[1:] if value.startswith(' ') else value
                    if field == 'data':
                        data.append(value)
                    elif field == 'event':
                        event = value
                    elif field == 'id' and '\x00' not in value:
                        ident = value
                    elif field == 'retry' and value.isdecimal():
                        retry = int(value)
            if data or event or ident is not None or (not self.managed and (not done)):
                raise StreamError('Event stream ended before a complete terminal frame')
        except (socket.timeout, TimeoutError) as e:
            raise APITimeoutError('Stream idle timeout') from e
        finally:
            self.close()
            if self._cancellation:
                self._cancellation.check()

class Resource:

    def __init__(self, client):
        self._client = client

class UploadResource(Resource):

    def upload_file(self, file: bytes, path: str, *, options: RequestOptions, mime_type='application/octet-stream'):
        if self._client.plane != 'app':
            raise ValueError('App authentication required')
        if not isinstance(file, bytes) or not path or (not options.idempotency_key):
            raise ValueError('bytes, path and idempotency_key required')
        end = time.monotonic() + (options.timeout or self._client.timeout)
        stage = 'create'
        sid = None
        from dataclasses import replace

        def remaining():
            return _positive(end - time.monotonic())
        try:
            session = self._client.request('appCreateDriveDirectUpload', {}, dict(path=path, size=len(file), mime_type=mime_type, upload_mode='single'), replace(options, timeout=remaining())).data
            sid = session.get('session_id')
            if not sid or session.get('upload_mode') != 'single' or session.get('status') not in ('pending', 'completed'):
                raise APIProtocolError('Invalid upload session')
            if session['status'] != 'completed':
                stage = 'upload'
                upload = session['upload']
                u = urlsplit(upload['url'])
                h = upload.get('headers', {})
                if u.scheme != 'https' or not u.hostname or u.username or u.password or u.fragment:
                    raise APIProtocolError('Invalid signed upload URL')
                if any((k.lower() in {'authorization', 'cookie', 'proxy-authorization', 'x-qwenwork-csrf', 'x-request-id', 'idempotency-key'} for k in h)):
                    raise APIProtocolError('Unexpected business header in upload')
                c, r = self._client._send(upload['url'], 'PUT', h, file, remaining())
                try:
                    if not 200 <= r.status < 300:
                        raise APIProtocolError('Object upload failed', status=r.status)
                finally:
                    self._client._release(c)
            stage = 'complete'
            result = self._client.request('appCompleteDriveDirectUpload', {'session_id': sid}, None, replace(options, idempotency_key=None, timeout=remaining())).data
            if not result.get('file'):
                raise APIProtocolError('Missing registered file')
            return result['file']
        except Exception as e:
            raise UploadError(stage, sid) from e
