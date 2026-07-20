from flask import  request
from app import app
from app.redis_client import redis_client
from app.algorithm_selector import ALGORITHMS




@app.route("/")
def home():

    # Which algorithm should we use?
    algorithm = request.args.get("algorithm", "sliding")

    # Check if it exists
    if algorithm not in ALGORITHMS:
        return {
            "error": "Unknown algorithm"
        }, 400

    # Get the chosen algorithm
    selected_algorithm = ALGORITHMS[algorithm]

    # For now we'll identify users by IP
    client_id = request.args.get("client",request.remote_addr)

    # Run the algorithm
    from app.limiter import run_rate_limiter
    return run_rate_limiter(
        selected_algorithm,
        redis_client,
        client_id

    )