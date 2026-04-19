import allure
import pytest

from api_requests import create_order
from data import ORDER_PAYLOAD, ORDER_COLORS


class TestCreateOrder:

    @allure.title("Создание заказа с разными вариантами цвета")
    @pytest.mark.parametrize("color", ORDER_COLORS)
    def test_create_order_with_different_colors_success(self, color):
        with allure.step(f"Подготовить данные заказа с цветом: {color}"):
            order_data = ORDER_PAYLOAD.copy()
            order_data["color"] = color

        with allure.step("Отправить запрос на создание заказа"):
            response = create_order(order_data)
            response_body = response.json()

        with allure.step("Проверить, что заказ создан и в ответе есть track"):
            assert response.status_code == 201
            assert "track" in response_body
        