from app.config import CLIENT_LIMITS

def get_client_limit(client_id):
    return CLIENT_LIMITS.get(
        client_id,
        CLIENT_LIMITS["default"]
    )