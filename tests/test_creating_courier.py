import sys
sys.path.append(r'C:\Users\Алексей\Desktop\Sprint_7')
import pytest
import allure
import requests
import json

from create_method import NewCourier
from create_method import DataCourierInv
from endpoints import Endpoints


class TestCreateCourier:

    @allure.title('Проверка кода и текста ответа при создании нового курьера')
    @allure.description('Создаём нового курьера, проверяем код и текст ответа и удаляем созданного курьера')
    def test_registration_courier(self, courier):
        courier_data = courier
        assert courier_data["status_code"] == 201
        assert courier_data["response_text"] == '{"ok":true}'


    @allure.title('Проверка кода и текста ответа при создании двух одинаковых курьеров')
    @allure.description('Дважды создаём курьера, проверяем код и текст ответа и удаляем курьера')
    def test_registration_two_courier(self, courier):         
        response = requests.post(f'https://qa-scooter.praktikum-services.ru{Endpoints.create_courier}', data=(courier))
        assert response.status_code == 409
        assert "Этот логин уже используется" in response.text


    @allure.title('Проверка кода ответа при создании курьера без заполнения обязательных полей Login и Password')
    @allure.description('Отправляем запрос на создание курьера не заполняя обязательные полея Login и Password')
    @pytest.mark.parametrize('courier_data', [DataCourierInv.no_login, DataCourierInv.no_password])
    def test_courier_registration_without_data_failed(self, courier_data):
        response = requests.post(f'https://qa-scooter.praktikum-services.ru{Endpoints.create_courier}', data=courier_data)
        assert response.status_code == 400
        assert "Недостаточно данных для создания учетной записи" in response.text
