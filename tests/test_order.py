import json
import allure
import pytest
import requests
from create_method import DataCourierInv
from endpoints import Endpoints
from urls import Urls
from data import *

class TestOrderCreate:

    @allure.title('Проверка оформления заказа с разным набором цветов')
    @allure.description('Отправляем запрос на создание заказа с поочередным добавлением различных цветов и проверяем ответ')
    @pytest.mark.parametrize('color', [{"color": ["BLACK"]}, {"color": ["GREY"]}, {"color": ["BLACK", "GRAY"]}, {"color": [""]}])
    def test_create_order_success(self, color):
        headers = {"Content-type": "application/json"}
        data = data.data_order
        data.update(color)
        data = json.dumps(data)
        response = requests.post(f'{Urls.scooter_praktikum}{Endpoints.create_order}', headers=headers, data=data)
        assert response.status_code == 201
        assert response_text_for_create_order_success in response.text