import allure
from helpers import login_user
from constants import BASE_URL, MSG_INCORRECT_CREDENTIALS

@allure.feature("Логин пользователя")
class TestLoginUser:

    @allure.title("Логин под существующим пользователем")
    def test_login_existing_user(self, registered_user):
        response = login_user(registered_user["email"], registered_user["password"])
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True
        assert data["user"]["email"] == registered_user["email"]
        assert data["accessToken"].startswith("Bearer ")
        assert isinstance(data["refreshToken"], str) and data["refreshToken"]

    @allure.title("Логин с неверным паролем")
    def test_login_wrong_password(self, registered_user):
        response = login_user(registered_user["email"], "wrong_password")
        assert response.status_code == 401
        assert response.json()["success"] is False
        assert response.json()["message"] == MSG_INCORRECT_CREDENTIALS

    @allure.title("Логин с неверным логином")
    def test_login_wrong_email(self):
        response = login_user("nonexistent@yandex.ru", "password123")
        assert response.status_code == 401
        assert response.json()["success"] is False
        assert response.json()["message"] == MSG_INCORRECT_CREDENTIALS