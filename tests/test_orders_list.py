import allure
import requests
from endpoints import Endpoints
from urls import Urls
from data import *


class TestOrdersList:

    @allure.title('Проверка получения списка заказов')
    @allure.description('Получаем списки заказов и проверяем ответ')
    def test_list_orders(self):
        response = requests.get(f'{Urls.scooter_praktikum}{Endpoints.get_orders_list}')
        assert response.status_code == 200
        assert response_text_for_list_orders in response.text
        