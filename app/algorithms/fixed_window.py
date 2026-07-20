import redis
from flask import jsonify
from app.client_limits import get_client_limit
from app.logger import logger
WINDOW = 60

def check(redis_client, client_id):

    limit = get_client_limit(client_id)

    
    key = f"fixed:{client_id}"

    current = redis_client.get(key)

    if current is None:
            redis_client.set(key, 1, ex=WINDOW)

            logger.info(
                f"Client={client_id} | Algorithm=Fixed Window | Status=ALLOWED"
            )

            return jsonify({
                "message": "Allowed",
                "algorithm": "Fixed Window",
                "requests_left": limit - 1
            })

    current = int(current)

    if current >= limit:
            return jsonify({
                "error": "Rate limit exceeded",
                "algorithm": "Fixed Window"
            }), 429

    redis_client.incr(key)

    logger.info(
            f"Client={client_id} | Algorithm=Fixed Window | Status=ALLOWED"
        )

    return jsonify({
            "message": "Allowed",
            "algorithm": "Fixed Window",
            "requests_left": limit - current - 1
        })

    