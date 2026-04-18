import allure

from api_requests import get_orders


class TestOrdersList:

    @allure.title("Получение списка заказов")
    def test_get_orders_list_success(self):
        # Отправляем запрос на получение списка заказов
        response = get_orders()
        response_body = response.json()

        assert response.status_code == 200
        assert "orders" in response_body
        assert isinstance(response_body["orders"], list)
        