import os
from flask import Flask
from redis import Redis
app = Flask(__name__)
cache = Redis(host=os.getenv('REDIS_HOST', 'redis'), decode_responses=True)
@app.get('/')
def index():
    return {'visits': cache.incr('visits')}
