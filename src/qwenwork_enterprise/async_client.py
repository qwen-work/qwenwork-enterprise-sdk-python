"""Async adapter using cancellable native I/O in asyncio worker threads."""
import asyncio
from dataclasses import replace
from .core import Cancellation, RequestOptions, Resource, EventStream
from .api import QwenWorkAdmin, QwenWorkApp

class AsyncEventStream:
    def __init__(self,stream):self._stream=stream;self._iterator=iter(stream)
    @property
    def last_event_id(self):return self._stream.last_event_id
    async def close(self):await asyncio.to_thread(self._stream.close)
    async def __aenter__(self):return self
    async def __aexit__(self,*args):await self.close()
    def __aiter__(self):return self
    async def __anext__(self):
        sentinel=object()
        try:value=await asyncio.to_thread(next,self._iterator,sentinel)
        except asyncio.CancelledError:
            await self.close();raise
        if value is sentinel:raise StopAsyncIteration
        return value

class _AsyncResource:
    def __init__(self,sync):self._sync=sync
    def __getattr__(self,name):
        value=getattr(self._sync,name)
        if isinstance(value,Resource):return _AsyncResource(value)
        if name=='iterate':
            async def iterate(*args,**kwargs):
                cancellation=Cancellation();kwargs['options']=replace(kwargs.get('options') or RequestOptions(),cancellation=cancellation)
                iterator=value(*args,**kwargs);sentinel=object()
                try:
                    while True:
                        item=await asyncio.to_thread(next,iterator,sentinel)
                        if item is sentinel:return
                        yield item
                finally:cancellation.cancel()
            return iterate
        async def call(*args,**kwargs):
            cancellation=Cancellation();kwargs['options']=replace(kwargs.get('options') or RequestOptions(),cancellation=cancellation)
            try:result=await asyncio.to_thread(value,*args,**kwargs)
            except asyncio.CancelledError:cancellation.cancel();raise
            return AsyncEventStream(result) if isinstance(result,EventStream) else result
        return call
    async def close(self):self._sync.close()
    async def __aenter__(self):return self
    async def __aexit__(self,*args):await self.close()
class AsyncQwenWorkAdmin(_AsyncResource):
    def __init__(self,*args,**kwargs):super().__init__(QwenWorkAdmin(*args,**kwargs))
class AsyncQwenWorkApp(_AsyncResource):
    def __init__(self,*args,**kwargs):super().__init__(QwenWorkApp(*args,**kwargs))
