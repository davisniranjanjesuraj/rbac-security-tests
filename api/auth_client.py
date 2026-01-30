import requests

BASE_URL = "http://127.0.0.1:5000"

def login(username, password):
    response = requests.post(
        f"{BASE_URL}/auth/login",
        json={
            "username": username,
            "password": password
        }
    )
    response.raise_for_status()
    return response.json()["access_token"]
