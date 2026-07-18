from flask import jsonify
import time

LIMIT = 5
WINDOW = 60

def check(redis_client, client_id):

    key = f"sliding:{client_id}"

    now = time.time()

    redis_client.zremrangebyscore(key, 0, now - WINDOW)

    count = redis_client.zcard(key)

    if count >= LIMIT:
        return jsonify({
            "error": "Rate limit exceeded",
            "algorithm": "Sliding Window"
        }), 429

    redis_client.zadd(key, {str(now): now})
    redis_client.expire(key, WINDOW)

    return jsonify({
        "message": "Allowed",
        "algorithm": "Sliding Window",
        "requests_left": LIMIT-count-1
    })