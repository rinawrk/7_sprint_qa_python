# Базовый адрес для API сервиса
BASE_URL = "https://qa-scooter.praktikum-services.ru/api/v1"

# Ручки курьера
CREATE_COURIER_URL = f"{BASE_URL}/courier"
LOGIN_COURIER_URL = f"{BASE_URL}/courier/login"
DELETE_COURIER_URL = f"{BASE_URL}/courier/"

# Ручки заказа
CREATE_ORDER_URL = f"{BASE_URL}/orders"
GET_ORDERS_URL = f"{BASE_URL}/orders"

# ===== Дополнительно =====

# Ручка принять заказ
ACCEPT_ORDER_URL = f"{BASE_URL}/orders/accept/"

# Ручка получить заказ по номеру
GET_ORDER_BY_TRACK_URL = f"{BASE_URL}/orders/track"