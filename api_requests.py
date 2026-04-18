import allure
import requests

from urls import (
    CREATE_COURIER_URL,
    LOGIN_COURIER_URL,
    DELETE_COURIER_URL,
    CREATE_ORDER_URL,
    GET_ORDERS_URL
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
