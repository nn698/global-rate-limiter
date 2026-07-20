import redis
from flask import jsonify
from app.logger import logger


def run_rate_limiter(algorithm, redis_client, client_id):
    try:
        return algorithm.check(
            redis_client=redis_client,
            client_id=client_id
        )

    except redis.ConnectionError:

        logger.warning(
            f"Redis unavailable. Allowing request for {client_id}."
        )

        return jsonify({
            "message": "Allowed (Fail-Safe Mode)",
            "warning": "Redis is unavailable"
        }), 200