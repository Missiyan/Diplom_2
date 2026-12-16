import allure
import pytest
from conftest import random_email
from constants import BASE_URL, MSG_UNAUTHORIZED

@allure.feature("Изменение данных пользователя")
class TestUpdateUser:

    @allure.title("Изменение email с авторизацией")
    def test_update_email_authorized(self, api_client, registered_user, auth_headers):
        new_email = random_email()
        response = api_client.patch(
            f"{BASE_URL}/auth/user",
            headers=auth_headers,
            json={"email": new_email},
        )
        assert response.status_code == 200
        assert response.json()["user"]["email"] == new_email

    @allure.title("Изменение name с авторизацией")
    def test_update_name_authorized(self, api_client, registered_user, auth_headers):
        response = api_client.patch(
            f"{BASE_URL}/auth/user",
            headers=auth_headers,
            json={"name": "New Nn"},
        )
        assert response.status_code == 200
        assert response.json()["user"]["name"] == "New Nn"

    @allure.title("Изменение password с авторизацией")
    def test_update_password_authorized(self, api_client, registered_user, auth_headers):
        response = api_client.patch(
            f"{BASE_URL}/auth/user",
            headers=auth_headers,
            json={"password": "new_password123"},
        )
        assert response.status_code == 200
        assert response.json()["user"]["name"] == registered_user["name"]

    @allure.title("Изменение данных без авторизации")
    @pytest.mark.parametrize("field, value", [
        ("email", "new_email@yandex.ru"),
        ("name", "New Nn"),
        ("password", "new_password123"),
    ])
    def test_update_user_unauthorized(self, api_client, field, value):
        response = api_client.patch(
            f"{BASE_URL}/auth/user",
            json={field: value},
        )
        assert response.status_code == 401
        assert response.json()["success"] is False
        assert response.json()["message"] == MSG_UNAUTHORIZED