from core.api.auth import get_token
from core.api.client import APIClient
from core.utils.config import BASE_URL

def test_create_post():
    token = get_token(BASE_URL, "testuser", "1234")
    client = APIClient(BASE_URL, token)

    payload = {
        "title": "New Post",
        "content": "This is a test post",
        "public": True
    }

    response = client.post("/posts", payload)

    assert response.status_code == 200
    assert response.json()["title"] == "New Post"


def test_list_posts():
    client = APIClient(BASE_URL)

    response = client.get("/posts")
    
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_list_posts_byId(id):
    client = APIClient(BASE_URL)

    response = client.get(f"/posts/{id}")
    
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def update_post(post_id, token, title, content):
    headers = {"Authorization": f"Bearer {token}"}
    payload = {"title": title, "content": content}
    client = APIClient(BASE_URL)

    response = client.put(
        f"{BASE_URL}/posts/{post_id}",
        json=payload,
        headers=headers
    )

    return response