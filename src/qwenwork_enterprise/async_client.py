"""Async adapter using cancellable native I/O in asyncio worker threads."""
import asyncio
from dataclasses import replace
from .core import Cancellation, RequestOptions, Resource, EventStream
from .api import QwenWorkAdmin, QwenWorkApp

class AsyncEventStream:

    def __init__(self, stream, cleanup=lambda: None):
        self._stream = stream
        self._iterator = iter(stream)
        self._cleanup = cleanup

    @property
    def last_event_id(self):
        return self._stream.last_event_id

    async def close(self):
        try:
            await asyncio.to_thread(self._stream.close)
        finally:
            self._cleanup()

    async def __aenter__(self):
        return self

    async def __aexit__(self, *args):
        await self.close()

    def __aiter__(self):
        return self

    async def __anext__(self):
        sentinel = object()
        try:
            value = await asyncio.to_thread(next, self._iterator, sentinel)
        except BaseException:
            await self.close()
            raise
        if value is sentinel:
            self._cleanup()
            raise StopAsyncIteration
        return value

def _options(kwargs):
    options = kwargs.get('options') or RequestOptions()
    cancellation = Cancellation()
    unlink = options.cancellation.add(cancellation.cancel) if options.cancellation else lambda: None
    kwargs['options'] = replace(options, cancellation=cancellation)
    return cancellation, unlink

class _AsyncResource:

    def __init__(self, sync):
        self._sync = sync

    def __getattr__(self, name):
        value = getattr(self._sync, name)
        if isinstance(value, Resource):
            return _AsyncResource(value)
        if name == 'iterate':

            async def iterate(*args, **kwargs):
                cancellation, unlink = _options(kwargs)
                iterator = value(*args, **kwargs)
                sentinel = object()
                try:
                    while True:
                        item = await asyncio.to_thread(next, iterator, sentinel)
                        if item is sentinel:
                            return
                        yield item
                finally:
                    cancellation.cancel()
                    unlink()
            return iterate

        async def call(*args, **kwargs):
            cancellation, unlink = _options(kwargs)
            handed = False
            try:
                result = await asyncio.to_thread(value, *args, **kwargs)
                if isinstance(result, EventStream):
                    handed = True
                    return AsyncEventStream(result, unlink)
                return result
            except asyncio.CancelledError:
                cancellation.cancel()
                raise
            finally:
                if not handed:
                    unlink()
        return call

    async def close(self):
        self._sync.close()

    async def __aenter__(self):
        return self

    async def __aexit__(self, *args):
        await self.close()

class AsyncQwenWorkAdmin(_AsyncResource):

    def __init__(self, *args, **kwargs):
        super().__init__(QwenWorkAdmin(*args, **kwargs))

class AsyncQwenWorkApp(_AsyncResource):

    def __init__(self, *args, **kwargs):
        super().__init__(QwenWorkApp(*args, **kwargs))
