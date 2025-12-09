from core.api.client import APIClient
from core.api.auth import get_token
from core.utils.config import BASE_URL

def test_create_user():
    client = APIClient(BASE_URL)

    payload = {
        "username": "user123",
        "password": "1234"
    }

    response = client.post("/users", payload)
    
    assert response.status_code == 200
    assert response.json()["username"] == "user123"


def test_list_users():
    client = APIClient(BASE_URL)

    response = client.get("/users/me")
    
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_list_users_items():
    client = APIClient(BASE_URL)

    response = client.get("/users/me/items/")
    
    assert response.status_code == 200
    assert isinstance(response.json(), list)
