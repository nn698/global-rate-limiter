from flask import Flask, request
import redis

from old_app import ALGORITHMS

app = Flask(__name__)

# Connect to Redis
r = redis.Redis(
    host="localhost",
    port=6379,
    decode_responses=True
)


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
    client_id = request.remote_addr

    # Run the algorithm
    return selected_algorithm.check(
        redis_client=r,
        client_id=client_id
    )


if __name__ == "__main__":
    app.run(debug=True)