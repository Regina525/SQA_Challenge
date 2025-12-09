import requests

def get_token(base_url, username, password):
    """Gera JWT a partir do endpoint /token"""
    payload = {"username": username, "password": password}
    response = requests.post(f"{base_url}/token", data=payload)
    assert response.status_code == 200, f"Token request failed: {response.text}"
    return response.json()["access_token"]

def auth_header(token):
    """Retorna header Authorization para requisições"""
    return {"Authorization": f"Bearer {token}"}
