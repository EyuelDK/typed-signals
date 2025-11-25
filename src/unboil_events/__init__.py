import asyncio
from typing import Generic, Callable, ParamSpec, TypeVar, Awaitable

__all__ = [
    "SyncEvent", 
    "AsyncEvent",
]

P = ParamSpec("P")


class BaseEvent(Generic[P]):

    def __init__(self):
        self.listeners: list[Callable[P, None]] = []

    def __call__(self, listener: Callable[P, None]):
        self.register(listener)
        return listener

    def has_listener(self) -> bool:
        return len(self.listeners) > 0

    def register(self, listener: Callable[P, None]):
        self.listeners.append(listener)

    def unregister(self, listener: Callable[P, None]):
        self.listeners.remove(listener)


class SyncEvent(BaseEvent[P]):

    def invoke(self, *args: P.args, **kwargs: P.kwargs):
        for listener in self.listeners:
            listener(*args, **kwargs)


class AsyncEvent(BaseEvent[P]):
    
    def __init__(self):
        super().__init__()
        self.listeners: list[Callable[P, Awaitable[None]]] = []

    def register(self, listener: Callable[P, Awaitable[None]]):
        self.listeners.append(listener)

    def unregister(self, listener: Callable[P, Awaitable[None]]):
        self.listeners.remove(listener)

    async def ainvoke(self, *args: P.args, **kwargs: P.kwargs):
        for listener in self.listeners:
            await listener(*args, **kwargs)

    async def ginvoke(self, *args: P.args, **kwargs: P.kwargs):
        await asyncio.gather(
            *(listener(*args, **kwargs) for listener in self.listeners)
        )