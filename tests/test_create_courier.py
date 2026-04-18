import allure
import pytest

from api_requests import create_courier

from data import (
    CREATE_COURIER_EMPTY_FIELDS_MESSAGE,
    CREATE_COURIER_DUPLICATE_MESSAGE
)

from helpers import generate_courier_data, cleanup_courier


class TestCreateCourier:

    @allure.title("Создание курьера с валидными данными")
    def test_create_courier_success(self):
        # Генерируем нового курьера
        courier_data = generate_courier_data()

        response = create_courier(courier_data)
        response_body = response.json()

        # После проверки создания удаляем тестового курьера
        cleanup_courier(courier_data)

        assert response.status_code == 201
        assert response_body == {"ok": True}

    @allure.title("Нельзя создать двух одинаковых курьеров")
    def test_create_two_same_couriers_returns_error(self):
        # Создаём курьера первый раз
        courier_data = generate_courier_data()
        create_courier(courier_data)

        # Повторно отправляем те же данные
        response = create_courier(courier_data)
        response_body = response.json()

        # Удаляем первого созданного курьера
        cleanup_courier(courier_data)

        assert response.status_code == 409
        assert response_body["message"] == CREATE_COURIER_DUPLICATE_MESSAGE

    @allure.title("Нельзя создать курьера без обязательного поля")
    @pytest.mark.parametrize("missing_field", ["login", "password"])
    def test_create_courier_without_required_field_returns_error(self, missing_field):
        # Генерируем валидные данные и удаляем из них одно обязательное поле (убираю ключ, а не передаю пустое поле)
        courier_data = generate_courier_data()
        courier_data.pop(missing_field)

        response = create_courier(courier_data)
        response_body = response.json()

        assert response.status_code == 400
        assert response_body["message"] == CREATE_COURIER_EMPTY_FIELDS_MESSAGE
        