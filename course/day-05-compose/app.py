import os

from flask import Flask
from redis import Redis
from redis.exceptions import RedisError

app = Flask(__name__)
cache = Redis(
    host=os.getenv("REDIS_HOST", "redis"),
    decode_responses=True,
    socket_connect_timeout=3,
    socket_timeout=3,
)


@app.get("/")
def index():
    try:
        return {"visits": cache.incr("visits")}
    except RedisError:
        app.logger.exception("Redis visit counter unavailable")
        return {"error": "Visit counter unavailable"}, 503
