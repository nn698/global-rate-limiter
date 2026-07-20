import redis
from flask import jsonify
import time
from app.client_limits import get_client_limit
from app.logger import logger

WINDOW = 60

def check(redis_client, client_id):
    limit = get_client_limit(client_id)
    key = f"sliding:{client_id}"

    now = time.time()

    redis_client.zremrangebyscore(key, 0, now - WINDOW)

    count = redis_client.zcard(key)

    if count >= limit:
        return jsonify({
            "error": "Rate limit exceeded",
            "algorithm": "Sliding Window"
        }), 429

    redis_client.zadd(key, {str(now): now})
    redis_client.expire(key, WINDOW)
    logger.info(
    f"Client={client_id} | Algorithm=Sliding Window | Status=ALLOWED"
)
    return jsonify({
        "message": "Allowed",
        "algorithm": "Sliding Window",
        "requests_left": limit-count-1
    })