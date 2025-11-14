from redis import Redis
from rq import Queue
from src.config.settings import get_settings


_redis = None
_queues: dict[str, Queue] = {}

def get_redis() -> Redis:
    global _redis
    if _redis is None:
        settings = get_settings()
        _redis = Redis.from_url(settings.redis.url)
    return _redis

def get_queue(name: str = "fraud-alerts") -> Queue:
    if name not in _queues:
        _queues[name] = Queue(name, connection=get_redis(), default_timeout=300)
    return _queues[name]