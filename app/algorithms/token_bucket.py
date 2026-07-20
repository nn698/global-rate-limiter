import redis
import time
from flask import jsonify
from app.logger import logger
REFILL_RATE = 1
CAPACITY = 5

def check(redis_client, client_id):

    key = f"token:{client_id}"

    data = redis_client.hgetall(key)

    now = time.time()

    if not data:

        tokens = CAPACITY
        last_refill = now

    else:

        tokens = float(data["tokens"])
        last_refill = float(data["last_refill"])

        elapsed = now - last_refill

        tokens = min(
            CAPACITY,
            tokens + elapsed * REFILL_RATE
        )

    if tokens < 1:

        redis_client.hset(key, mapping={
            "tokens": tokens,
            "last_refill": now
        })

        return jsonify({
            "error":"Rate limit exceeded",
            "algorithm":"Token Bucket"
        }),429

    tokens -= 1

    redis_client.hset(key,mapping={
        "tokens":tokens,
        "last_refill":now
    })
    logger.info(
    f"Client={client_id} | Algorithm=Token Bucket | Status=ALLOWED"
)
    return jsonify({
        "message":"Allowed",
        "algorithm":"Token Bucket",
        "tokens_left":round(tokens,2)
    })