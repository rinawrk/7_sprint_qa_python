import allure
import pytest

from api_requests import login_courier

from data import (
    LOGIN_COURIER_EMPTY_FIELDS_MESSAGE,
    LOGIN_COURIER_NOT_FOUND_MESSAGE
)

from helpers import make_login_data, generate_courier_data


class TestLoginCourier:

    @allure.title("Логин курьера с валидными данными")
    def test_login_courier_success(self, created_courier):
        # Собираем данные для логина из данных созданного курьера
        login_data = make_login_data(created_courier)

        # Отправляем запрос на логин курьера
        response = login_courier(login_data)
        response_body = response.json()

        assert response.status_code == 200
        assert "id" in response_body

    @allure.title("Нельзя залогиниться с неверным логином")
    def test_login_courier_with_wrong_login_returns_error(self, created_courier):
        # Берём валидные данные для логина и подменяем логин
        login_data = make_login_data(created_courier)
        login_data["login"] = generate_courier_data()["login"]

        # Отправляем запрос на логин курьера
        response = login_courier(login_data)
        response_body = response.json()

        assert response.status_code == 404
        assert response_body["message"] == LOGIN_COURIER_NOT_FOUND_MESSAGE

    @allure.title("Нельзя залогиниться с неверным паролем")
    def test_login_courier_with_wrong_password_returns_error(self, created_courier):
        # Берём валидные данные для логина и подменяем пароль
        login_data = make_login_data(created_courier)
        login_data["password"] = generate_courier_data()["password"]

        # Отправляем запрос на логин курьера
        response = login_courier(login_data)
        response_body = response.json()

        assert response.status_code == 404
        assert response_body["message"] == LOGIN_COURIER_NOT_FOUND_MESSAGE

    @allure.title("Нельзя залогиниться без логина")
    def test_login_courier_without_login_returns_error(self):
        # Готовим данные с пустым обязательным полем login
        login_data = {
            "login": "",
            "password": generate_courier_data()["password"]
        }

        # Отправляем запрос на логин курьера
        response = login_courier(login_data)
        response_body = response.json()

        assert response.status_code == 400
        assert response_body["message"] == LOGIN_COURIER_EMPTY_FIELDS_MESSAGE

    @allure.title("Нельзя залогиниться без пароля")
    def test_login_courier_without_password_returns_error(self):
        # Готовим данные с пустым обязательным полем password
        login_data = {
            "login": generate_courier_data()["login"],
            "password": ""
        }

        # Отправляем запрос на логин курьера
        response = login_courier(login_data)
        response_body = response.json()

        assert response.status_code == 400
        assert response_body["message"] == LOGIN_COURIER_EMPTY_FIELDS_MESSAGE

    @allure.title("Нельзя залогиниться несуществующим курьером")
    def test_login_nonexistent_courier_returns_error(self):
        # Генерируем данные курьера, которого нет в системе
        courier_data = generate_courier_data()
        login_data = make_login_data(courier_data)

        # Отправляем запрос на логин курьера
        response = login_courier(login_data)
        response_body = response.json()

        assert response.status_code == 404
        assert response_body["message"] == LOGIN_COURIER_NOT_FOUND_MESSAGE
