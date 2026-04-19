import allure

from api_requests import create_order, get_order_by_track
from data import (
    ORDER_PAYLOAD,
    GET_ORDER_EMPTY_TRACK_MESSAGE,
    GET_ORDER_NOT_FOUND_MESSAGE
)


class TestGetOrderByTrack:

    @allure.title("Получение заказа по его номеру")
    def test_get_order_by_track_success(self):
        with allure.step("Создать заказ и получить его track"):
            order_data = ORDER_PAYLOAD.copy()
            order_data["color"] = ["BLACK"]

            # Отправляем запрос на создание заказа
            create_response = create_order(order_data)
            track = create_response.json()["track"]

        with allure.step("Отправить запрос на получение заказа по track"):
            response = get_order_by_track(track)
            response_body = response.json()

        with allure.step("Проверить, что вернулся нужный заказ"):   
            assert response.status_code == 200
            assert "order" in response_body
            assert response_body["order"]["track"] == track


    @allure.title("Нельзя получить заказ без номера")
    def test_get_order_without_track_returns_error(self):
        with allure.step("Отправить запрос на получение заказа без параметра t"):
            response = get_order_by_track()
            response_body = response.json()

        with allure.step("Проверить ошибку о недостатке данных"):
            assert response.status_code == 400
            assert response_body["message"] == GET_ORDER_EMPTY_TRACK_MESSAGE


    @allure.title("Нельзя получить заказ по несуществующему номеру")
    def test_get_order_with_nonexistent_track_returns_error(self):
        with allure.step("Отправить запрос на получение заказа с несуществующим track"):
            response = get_order_by_track(999999999)
            response_body = response.json()

        with allure.step("Проверить ошибку о несуществующем заказе"):
            assert response.status_code == 404
            assert response_body["message"] == GET_ORDER_NOT_FOUND_MESSAGE
