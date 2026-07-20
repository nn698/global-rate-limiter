from app.client_limits import get_client_limit


def test_client_a_limit():
    assert get_client_limit("clientA") == 100


def test_client_b_limit():
    assert get_client_limit("clientB") == 5000


def test_unknown_client():
    assert get_client_limit("unknown") == 60