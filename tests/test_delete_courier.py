import allure

from api_requests import delete_courier
from data import (
    DELETE_COURIER_EMPTY_ID_MESSAGE,
    DELETE_COURIER_NOT_FOUND_MESSAGE
)
from helpers import get_courier_id


class TestDeleteCourier:

    @allure.title("Удаление существующего курьера")
    def test_delete_existing_courier_success(self, created_courier):
        with allure.step("Получить id созданного курьера"):
            courier_id = get_courier_id(created_courier)

        with allure.step("Отправить запрос на удаление курьера"):
            response = delete_courier(courier_id)
            response_body = response.json()

        with allure.step("Проверить, что курьер удалён"):
            assert response.status_code == 200
            assert response_body == {"ok": True}


    @allure.title("Нельзя удалить курьера без id")
    def test_delete_courier_without_id_returns_error(self):
        with allure.step("Отправить запрос на удаление курьера без id"):
            response = delete_courier("")
            response_body = response.json()

        with allure.step("Проверить ошибку при удалении без id"):
            assert response.status_code == 404
            assert response_body["message"] == DELETE_COURIER_EMPTY_ID_MESSAGE


    @allure.title("Нельзя удалить курьера с несуществующим id")
    def test_delete_courier_with_nonexistent_id_returns_error(self, created_courier):
        with allure.step("Получить id созданного курьера"):
            courier_id = get_courier_id(created_courier)

        with allure.step("Удалить курьера первый раз"):
            delete_courier(courier_id)

        with allure.step("Повторно отправить запрос на удаление с тем же id"):
            response = delete_courier(courier_id)
            response_body = response.json()

        with allure.step("Проверить ошибку при удалении несуществующего курьера"):
            assert response.status_code == 404
            assert response_body["message"] == DELETE_COURIER_NOT_FOUND_MESSAGE
