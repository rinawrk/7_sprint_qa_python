import pytest

from api_requests import create_courier
from helpers import generate_courier_data, cleanup_courier


@pytest.fixture
def created_courier():
    # Создаём нового курьера перед тестом.
    courier_data = generate_courier_data()
    create_courier(courier_data)

    # Передаём данные созданного курьера в тест.
    yield courier_data

    # После теста удаляем курьера.
    cleanup_courier(courier_data)
    