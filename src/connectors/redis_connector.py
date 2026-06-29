import datetime

from redis.asyncio import Redis


class RedisManager:
    def __init__(self, host="127.0.0.1", port=6379):
        self.host = host
        self.port = port

    async def connect(self):
        self.redis = Redis(host=self.host, port=self.port)

    async def delete(self, key: str):
        await self.redis.delete(key)

    async def pub_sub(self):
        self.pubsub = self.redis.pubsub()

    async def publish(self, channel, message):
        self.redis.pubsub(channel, message)

    async def receive(self, channel):
        await self.pubsub.subscribe(channel)
        async for message in self.pubsub.listen():
            return message.get("data", None)
        return None

    async def ping(self):
        await self.redis.set(name="test", value="test", ex=datetime.timedelta(seconds=1))

    async def set(self, key, value, exp, nx=False):
        await self.redis.set(name=key, value=value, ex=exp, nx=nx)

    async def get(self, key: str):
        return await self.redis.get(key)

    async def close(self):
        if self.redis:
            await self.redis.close()
