import sys
sys.path.append(r'C:\Users\Алексей\Desktop\Sprint_7')
import pytest
import allure
import requests
import json

import allure
import pytest
import requests
from create_method import DataCourierInv, NewCourier
from endpoints import Endpoints


class TestLoginCourier:

    @allure.title('Проверка авторизации курьера с валидными данными')
    @allure.description('Проверяем код и текст ответа при авторизации и удаляем курьера')
    def test_courier_login(self, courier):
        courier_data = courier
        response = NewCourier.login_courier(courier_data)
        assert response["status_code"] == 200
        assert response.get("id") == response["id"]

    @allure.title('Проверка кода и текста ответа при авторизации курьера с незаполненными полями Login и Password')
    @allure.description('Отправляем запрос для авторизации курьера с незаполненными полями Login и Password и проверяем код и текст ответа')
    @pytest.mark.parametrize('courier_data', [DataCourierInv.no_login, DataCourierInv.no_password])
    def test_courier_login_without_data_in_failed(self, courier_data):
        headers = {"Content-type": "application/json"}
        response = requests.post(f'https://qa-scooter.praktikum-services.ru{Endpoints.login_courier}', headers = headers,  data=courier_data)
        assert response.status_code == 400
        assert "Недостаточно данных для входа" in response.text

    @allure.title('Проверка кода и текста ответа при авторизации курьера с несуществующими данными')
    @allure.description('Отправляем запрос для авторизации курьера с несуществующими данными и проверяем код и текст ответа')
    def test_courier_login_with_non_existent_data(self):
        payload = {
        "login": "no",
        "password": "no"
        }
        response = requests.post(f'https://qa-scooter.praktikum-services.ru{Endpoints.login_courier}', data=payload)
        assert response.status_code == 404
        assert "Учетная запись не найдена" in response.text