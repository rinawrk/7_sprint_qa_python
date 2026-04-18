from faker import Faker

from api_requests import login_courier, delete_courier

# Дополнительно:
from api_requests import create_order, get_order_by_track
from data import ORDER_PAYLOAD


fake_en = Faker("en_US")
fake_ru = Faker("ru_RU")


def generate_courier_data():
    # Генерирует данные нового курьера
    return {
        "login": f"{fake_en.user_name()}{fake_en.random_int(1000, 9999)}",
        "password": fake_en.password(length=10, special_chars=False),
        "firstName": fake_ru.first_name()
    }


def make_login_data(courier_data):
    # Из данных курьера собирает данные для логина - нужны только login и password
    return {
        "login": courier_data["login"],
        "password": courier_data["password"]
    }


def get_courier_id(courier_data):
    # Получает id курьера через логин
    login_data = make_login_data(courier_data)
    response = login_courier(login_data)
    response_body = response.json()

    return response_body.get("id")


def cleanup_courier(courier_data):
    # Получаем id через логин и удаляем курьера - очистка после тестов
    courier_id = get_courier_id(courier_data)

    if courier_id:
        delete_courier(courier_id)

# ===== Дополнительно =====

def create_order_and_get_id():
    # Создаёт заказ и получает его id через track для тестов ручки принятия заказа
    order_data = ORDER_PAYLOAD.copy()
    order_data["color"] = ["BLACK"]

    create_response = create_order(order_data)
    track = create_response.json()["track"]

    order_response = get_order_by_track(track)
    order_id = order_response.json()["order"]["id"]

    return order_id
