# Заготовка тела запроса для создания заказа.
# Поле color будет подставляться в тесте отдельно.
ORDER_PAYLOAD = {
    "firstName": "Иван",
    "lastName": "Иванов",
    "address": "Москва, ул. Пушкина, 1",
    "metroStation": 4,
    "phone": "+79999999999",
    "rentTime": 5,
    "deliveryDate": "2026-05-01",
    "comment": "Тестовый заказ"
}

# Значения поля color для параметризации в тесте на создание заказа.
ORDER_COLORS = [
    ["BLACK"],
    ["GREY"],
    ["BLACK", "GREY"],
    []
]

# Сообщения об ошибках для ручки создания курьера
CREATE_COURIER_EMPTY_FIELDS_MESSAGE = "Недостаточно данных для создания учетной записи"
CREATE_COURIER_DUPLICATE_MESSAGE = "Этот логин уже используется. Попробуйте другой."

# Сообщения об ошибках для ручки логина курьера
LOGIN_COURIER_EMPTY_FIELDS_MESSAGE = "Недостаточно данных для входа"
LOGIN_COURIER_NOT_FOUND_MESSAGE = "Учетная запись не найдена"

# ===== Дополнительно =====

# Фактические сообщения об ошибках для ручки удаления курьера
DELETE_COURIER_EMPTY_ID_MESSAGE = "Not Found."
DELETE_COURIER_NOT_FOUND_MESSAGE = "Курьера с таким id нет."

# Сообщения об ошибках для ручки принятия заказа
ACCEPT_ORDER_EMPTY_DATA_MESSAGE = "Недостаточно данных для поиска"
ACCEPT_ORDER_EMPTY_ORDER_ID_MESSAGE = "Not Found."
ACCEPT_ORDER_NOT_FOUND_MESSAGE = "Заказа с таким id не существует"
ACCEPT_ORDER_COURIER_NOT_FOUND_MESSAGE = "Курьера с таким id не существует"

# Сообщения об ошибках для ручки получения заказа по номеру
GET_ORDER_EMPTY_TRACK_MESSAGE = "Недостаточно данных для поиска"
GET_ORDER_NOT_FOUND_MESSAGE = "Заказ не найден"
