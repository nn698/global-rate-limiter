import redis
import time
from flask import jsonify
from app.client_limits import get_client_limit
from app.logger import logger
CAPACITY = 5
LEAK_RATE = 1

def check(redis_client, client_id):

    key = f"leaky:{client_id}"

    data = redis_client.hgetall(key)

    now = time.time()

    if not data:

        water = 0
        last = now

    else:

        water = float(data["water"])
        last = float(data["last"])

        leaked = (now-last)*LEAK_RATE

        water=max(0,water-leaked)

    if water>=CAPACITY:

        return jsonify({
            "error":"Rate limit exceeded",
            "algorithm":"Leaky Bucket"
        }),429

    water+=1

    redis_client.hset(key,mapping={
        "water":water,
        "last":now
    })
    logger.info(
    f"Client={client_id} | Algorithm=Leaky Bucket | Status=ALLOWED"
)
    return jsonify({
        "message":"Allowed",
        "algorithm":"Leaky Bucket",
        "water_level":round(water,2)
    })