from rq import Worker
from src.worker.queue import get_redis

if __name__ == "__main__":
    # Listens on "fraud-alerts" by default
    Worker(["fraud-alerts"], connection=get_redis()).work()