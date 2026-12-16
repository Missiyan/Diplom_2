import allure
import pytest
from helpers import get_ingredients
from constants import BASE_URL, MSG_INGREDIENTS_REQUIRED

@allure.feature("Создание заказа")
class TestCreateOrder:

    @allure.title("Создание заказа с авторизацией и ингредиентами")
    def test_create_order_authorized_with_ingredients(self, api_client, auth_headers):
        ingredients = get_ingredients()
        ids = [ingredients[0]["_id"], ingredients[1]["_id"]]
        response = api_client.post(
            f"{BASE_URL}/orders",
            headers=auth_headers,
            json={"ingredients": ids},
        )
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True
        assert isinstance(data["order"]["number"], int)
        assert "order" in data
        assert "number" in data["order"]

    @allure.title("Создание заказа без авторизации")
    def test_create_order_unauthorized(self, api_client):
        ingredients = get_ingredients()
        response = api_client.post(
            f"{BASE_URL}/orders",
            json={"ingredients": [ingredients[0]["_id"]]},
        )
        assert response.status_code == 401 # падает, но в доке "только авторизованные пользователи могут делать заказы"
        data = response.json()
        assert data["success"] is False
        assert data["message"] == MSG_UNAUTHORIZED


    @allure.title("Создание заказа без ингредиентов")
    def test_create_order_no_ingredients(self, api_client, auth_headers):
        response = api_client.post(
            f"{BASE_URL}/orders",
            headers=auth_headers,
            json={"ingredients": []},
        )
        assert response.status_code == 400
        assert response.json()["success"] is False
        assert response.json()["message"] == MSG_INGREDIENTS_REQUIRED

    @allure.title("Создание заказа с неверным хешем ингредиента")
    def test_create_order_invalid_hash(self, api_client, auth_headers):
        response = api_client.post(
            f"{BASE_URL}/orders",
            headers=auth_headers,
            json={"ingredients": ["invalid_hash_123"]},
        )
        assert response.status_code == 500
