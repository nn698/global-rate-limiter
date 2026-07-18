from flask import jsonify

LIMIT = 5
WINDOW = 60

def check(redis_client, client_id):

    key = f"fixed:{client_id}"

    current = redis_client.get(key)

    if current is None:
        redis_client.set(key, 1, ex=WINDOW)

        return jsonify({
            "message":"Allowed",
            "algorithm":"Fixed Window",
            "requests_left":LIMIT-1
        })

    current = int(current)

    if current >= LIMIT:
        return jsonify({
            "error":"Rate limit exceeded",
            "algorithm":"Fixed Window"
        }),429

    redis_client.incr(key)

    return jsonify({
        "message":"Allowed",
        "algorithm":"Fixed Window",
        "requests_left":LIMIT-current-1
    })