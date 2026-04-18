import requests

from urls import (
    CREATE_COURIER_URL,
    LOGIN_COURIER_URL,
    DELETE_COURIER_URL,
    CREATE_ORDER_URL,
    GET_ORDERS_URL
)

# Отправляет запрос на создание нового курьера
def create_courier(payload):
    return requests.post(CREATE_COURIER_URL, json=payload)

# Отправляет запрос на логин курьера
def login_courier(payload):
    return requests.post(LOGIN_COURIER_URL, json=payload)

# Удаляет курьера по его id
def delete_courier(courier_id):
    return requests.delete(f"{DELETE_COURIER_URL}{courier_id}")

# Отправляет запрос на создание заказа
def create_order(payload):
    return requests.post(CREATE_ORDER_URL, json=payload)

# Получает список заказов
def get_orders():
    return requests.get(GET_ORDERS_URL)
