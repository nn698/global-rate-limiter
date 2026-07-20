from app import app


def test_unknown_algorithm():
    client = app.test_client()

    response = client.get("/?algorithm=unknown")

    assert response.status_code == 400