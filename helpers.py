import requests
from constants import BASE_URL

def register_user(email, password, name):
    return requests.post(
        f"{BASE_URL}/auth/register",
        json={"email": email, "password": password, "name": name},
    )

def login_user(email, password):
    return requests.post(
        f"{BASE_URL}/auth/login",
        json={"email": email, "password": password},
    )

def get_ingredients():
    response = requests.get(f"{BASE_URL}/ingredients")
    return response.json()["data"]
