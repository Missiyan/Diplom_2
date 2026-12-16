import allure
from constants import BASE_URL, MSG_UNAUTHORIZED
from helpers import get_ingredients

@allure.feature("Получение заказов пользователя")
class TestGetOrders:

    def test_get_orders_authorized(self, api_client, auth_headers):
        # создаём заказ, чтобы список был не пуст
        ingredients = get_ingredients()
        api_client.post(
            f"{BASE_URL}/orders",
            headers=auth_headers,
            json={"ingredients": [ingredients[0]["_id"]]},
        )
        # получаем заказы
        response = api_client.get(f"{BASE_URL}/orders", headers=auth_headers)
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True
        assert isinstance(data["orders"], list)
        assert len(data["orders"]) >= 1
        assert isinstance(data["orders"][0]["number"], int)

    @allure.title("Получение заказов без авторизации")
    def test_get_orders_unauthorized(self, api_client):
        response = api_client.get(f"{BASE_URL}/orders")
        assert response.status_code == 401
        assert response.json()["success"] is False
        assert response.json()["message"] == MSG_UNAUTHORIZED