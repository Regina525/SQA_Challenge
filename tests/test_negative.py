from core.api.auth import get_token
from core.api.client import APIClient
from core.utils.config import BASE_URL

def test_user_cannot_delete_post():
    token_user = get_token(BASE_URL, "user2", "1234")

    user = APIClient(BASE_URL, token_user)

    post = user.post("/posts", {
        "title": "Post user1",
        "content": "abc",
        "public": True
    }).json()

    response = user.delete(f"/posts/{post['id']}")

    assert response.status_code == 403

    
def test_sql_injection_post_title():
    token = get_token(BASE_URL, "user", "pass123")
    client = APIClient(BASE_URL, token)

    payload = {
        "title": "'; DROP TABLE posts; --",
        "content": "test"
    }

    response = client.post("/posts", payload)

    assert response.status_code != 200 

 


