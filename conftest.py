import pytest
import requests
import random
import string
from constants import BASE_URL

def random_email():
    return f"test_{''.join(random.choices(string.ascii_lowercase, k=8))}@yandex.ru"

@pytest.fixture
def api_client():
    return requests.Session()

@pytest.fixture
def user_data():
    return {
        "email": random_email(),
        "password": "password123",
        "name": "Test User",
    }

@pytest.fixture
def cleanup_user(api_client):
    created_users = []

    def _register(email, password, name):
        response = api_client.post(
            f"{BASE_URL}/auth/register",
            json={"email": email, "password": password, "name": name},
        )
        if response.status_code == 200:
            created_users.append(response.json()["accessToken"])
        return response

    yield _register

    for token in created_users:
        api_client.delete(
            f"{BASE_URL}/auth/user",
            headers={"Authorization": token},
        )

@pytest.fixture
def registered_user(api_client, user_data):
    response = api_client.post(f"{BASE_URL}/auth/register", json=user_data)
    assert response.status_code == 200
    data = response.json()
    yield {
        "email": user_data["email"],
        "password": user_data["password"],
        "name": user_data["name"],
        "accessToken": data["accessToken"],
        "refreshToken": data["refreshToken"],
    }
    api_client.delete(
        f"{BASE_URL}/auth/user",
        headers={"Authorization": data["accessToken"]},
    )

@pytest.fixture
def auth_headers(registered_user):
    return {"Authorization": registered_user["accessToken"]}