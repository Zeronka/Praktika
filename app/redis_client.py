import redis
import json

r = redis.Redis(host="redis", port=6379, decode_responses=True)

class Cache:
    @staticmethod
    def get(key):
        val = r.get(key)
        return json.loads(val) if val else None

    @staticmethod
    def set(key, value):
        r.set(key, json.dumps(value), ex=300)