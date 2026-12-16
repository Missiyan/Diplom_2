import requests
import pytest
import allure
from helpers import register_user
from conftest import random_email
from constants import BASE_URL, MSG_USER_EXISTS, MSG_REQUIRED_FIELDS

@allure.feature("Создание пользователя")
class TestCreateUser:

    @allure.title("Создание уникального пользователя")
    def test_create_unique_user(self, cleanup_user):
        email = random_email()
        response = cleanup_user(email, "password123", "Test User")
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True
        assert data["user"]["email"] == email
        assert data["user"]["name"] == "Test User"
        assert data["accessToken"].startswith("Bearer ")
        assert isinstance(data["refreshToken"], str) and data["refreshToken"]
        
    @allure.title("Создание уже существующего пользователя")
    def test_create_existing_user(self, registered_user):
        response = register_user(
            registered_user["email"],
            registered_user["password"],
            registered_user["name"],
        )
        assert response.status_code == 403
        assert response.json()["success"] is False
        assert response.json()["message"] == MSG_USER_EXISTS

    @allure.title("Создание пользователя без обязательного поля")
    @pytest.mark.parametrize("missing_field", ["email", "password", "name"])
    def test_create_user_missing_field(self, missing_field):
        data = {"email": random_email(), "password": "password123", "name": "Test"}
        data.pop(missing_field)
        response = requests.post(f"{BASE_URL}/auth/register", json=data)
        assert response.status_code == 403
        assert response.json()["success"] is False
        assert response.json()["message"] == MSG_REQUIRED_FIELDS