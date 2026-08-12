
from flask import Flask
from flask_admin import Admin
from flask_admin.contrib import rediscli
from redis import Redis
from src.core.config.config import settings

app = Flask(__name__)
admin =Admin(app,index_view=None)
redis = rediscli.RedisCli(Redis(host=settings.REDIS_URL.host,port=settings.REDIS_URL.port),name="RedisClI")
admin.add_view(redis)

if __name__ == "__main__":
    app.run()
