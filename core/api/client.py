import requests

class APIClient:
    def __init__(self, base_url, token=None):
        self.base_url = base_url
        self.session = requests.Session()

        if token:
            self.session.headers.update({
                "Authorization": f"Bearer {token}"
            })

    def post(self, endpoint, payload=None):
        return self.session.post(f"{self.base_url}{endpoint}", json=payload)

    def get(self, endpoint):
        return self.session.get(f"{self.base_url}{endpoint}")

    def put(self, endpoint, payload=None):
        return self.session.put(f"{self.base_url}{endpoint}", json=payload)

    def delete(self, endpoint):
        return self.session.delete(f"{self.base_url}{endpoint}")
