import allure

from api_requests import accept_order
from data import (
    ACCEPT_ORDER_EMPTY_DATA_MESSAGE,
    ACCEPT_ORDER_NOT_FOUND_MESSAGE,
    ACCEPT_ORDER_COURIER_NOT_FOUND_MESSAGE,
    ACCEPT_ORDER_EMPTY_ORDER_ID_MESSAGE
)
from helpers import get_courier_id, create_order_and_get_id


class TestAcceptOrder:

    @allure.title("Принятие заказа существующим курьером")
    def test_accept_order_success(self, created_courier):
        # Получаем id созданного курьера
        courier_id = get_courier_id(created_courier)

        # Создаём заказ и получаем его id
        order_id = create_order_and_get_id()

        # Отправляем запрос на принятие заказа
        response = accept_order(order_id, courier_id)
        response_body = response.json()

        assert response.status_code == 200
        assert response_body == {"ok": True}

    @allure.title("Нельзя принять заказ без id курьера")
    def test_accept_order_without_courier_id_returns_error(self):
        # Создаём заказ и получаем его id
        order_id = create_order_and_get_id()

        # Отправляем запрос на принятие заказа без courierId
        response = accept_order(order_id)
        response_body = response.json()

        assert response.status_code == 400
        assert response_body["message"] == ACCEPT_ORDER_EMPTY_DATA_MESSAGE

    @allure.title("Нельзя принять заказ с несуществующим id курьера")
    def test_accept_order_with_wrong_courier_id_returns_error(self):
        # Создаём заказ и получаем его id
        order_id = create_order_and_get_id()

        # Отправляем запрос на принятие заказа с несуществующим courierId
        response = accept_order(order_id, 999999999)
        response_body = response.json()

        assert response.status_code == 404
        assert response_body["message"] == ACCEPT_ORDER_COURIER_NOT_FOUND_MESSAGE

    @allure.title("Нельзя принять заказ без id заказа")
    def test_accept_order_without_order_id_returns_error(self, created_courier):
        # Получаем id созданного курьера
        courier_id = get_courier_id(created_courier)

        # Отправляем запрос на принятие заказа без id заказа
        response = accept_order("", courier_id)
        response_body = response.json()

        assert response.status_code == 404
        assert response_body["message"] == ACCEPT_ORDER_EMPTY_ORDER_ID_MESSAGE

    @allure.title("Нельзя принять заказ с несуществующим id заказа")
    def test_accept_order_with_wrong_order_id_returns_error(self, created_courier):
        # Получаем id созданного курьера
        courier_id = get_courier_id(created_courier)

        # Отправляем запрос на принятие заказа с несуществующим id заказа
        response = accept_order(999999999, courier_id)
        response_body = response.json()

        assert response.status_code == 404
        assert response_body["message"] == ACCEPT_ORDER_NOT_FOUND_MESSAGE
    