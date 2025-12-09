from core.api.auth import get_token
from core.utils.config import BASE_URL


def test_get_jwt_token():
    token = get_token(BASE_URL, "user", "pass123")
    assert token is not None
