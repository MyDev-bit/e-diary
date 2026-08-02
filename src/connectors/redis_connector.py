import datetime
from typing import Self

from redis.asyncio import Redis


class RedisManager:
    def __init__(self, host="127.0.0.1", port=6379) -> None:
        self.host = host
        self.port = port

    async def connect(self) -> Self:
        self.redis = Redis(host=self.host, port=self.port)
        return self

    async def delete(self, key: str) -> None:
        await self.redis.delete(key)

    async def pub_sub(self) -> None:
        self.pubsub = self.redis.pubsub()

    async def publish(self, channel, message) -> None:
        # pyrefly: ignore [bad-argument-count]
        self.redis.pubsub(channel, message)

    async def receive(self, channel):
        await self.pubsub.subscribe(channel)
        async for message in self.pubsub.listen():
            return message.get("data", None)
        return None

    async def ping(self) -> None:
        await self.redis.set(name="test", value="test", ex=datetime.timedelta(seconds=1))

    async def set(self, key, value, exp, nx=False) -> None:
        await self.redis.set(name=key, value=value, ex=exp, nx=nx)

    async def get(self, key: str):
        return await self.redis.get(key)

    async def close(self) -> None:
        if self.redis:
            await self.redis.close()



