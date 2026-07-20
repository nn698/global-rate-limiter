import redis

redis_client = redis.Redis(
    host="localhost",
    port=6379,
    decode_responses=True
)
try:
    print("Testing Redis connection...")
    print(redis_client.ping())
    print("Redis connected!!")
except Exception as e:
    print("Redis Connection failed!")
    print(e)