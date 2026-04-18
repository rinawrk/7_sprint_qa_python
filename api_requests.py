import allure
import requests

from urls import (
    CREATE_COURIER_URL,
    LOGIN_COURIER_URL,
    DELETE_COURIER_URL,
    CREATE_ORDER_URL,
    GET_ORDERS_URL,
    ACCEPT_ORDER_URL,
    GET_ORDER_BY_TRACK_URL
)


@allure.step("Отправить запрос на создание курьера")
def create_courier(courier_data):
    # Создаёт нового курьера
    return requests.post(CREATE_COURIER_URL, json=courier_data)


@allure.step("Отправить запрос на логин курьера")
def login_courier(login_data):
    # Авторизует курьера
    return requests.post(LOGIN_COURIER_URL, json=login_data)


@allure.step("Отправить запрос на удаление курьера")
def delete_courier(courier_id):
    # Удаляет курьера по id
    return requests.delete(f"{DELETE_COURIER_URL}{courier_id}")


@allure.step("Отправить запрос на создание заказа")
def create_order(order_data):
    # Создаёт новый заказ
    return requests.post(CREATE_ORDER_URL, json=order_data)


@allure.step("Отправить запрос на получение списка заказов")
def get_orders():
    # Получает список заказов
    return requests.get(GET_ORDERS_URL)

# ===== Дополнительно =====

@allure.step("Отправить запрос на принятие заказа")
def accept_order(order_id, courier_id=None):
    # Принимает заказ по id заказа
    # courierId передаём в params, как query-параметр
    return requests.put(
        f"{ACCEPT_ORDER_URL}{order_id}",
        params={"courierId": courier_id}
    )

@allure.step("Отправить запрос на получение заказа по номеру")
def get_order_by_track(track=None):
    # Получает заказ по track
    # Если track не передан, отправляем запрос без параметра t
    if track is None:
        return requests.get(GET_ORDER_BY_TRACK_URL)

    return requests.get(
        GET_ORDER_BY_TRACK_URL,
        params={"t": track}
    )
