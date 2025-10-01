import pytest
import allure
import requests
import json
from urls import Urls
from create_method import NewCourier
from create_method import DataCourierInv
from endpoints import Endpoints
from data import *

class TestCreateCourier:

    @allure.title('Проверка кода и текста ответа при создании нового курьера')
    @allure.description('Создаём нового курьера, проверяем код и текст ответа и удаляем созданного курьера')
    def test_registration_courier(self):
        courier_data = NewCourier().register_new_courier_and_return_data()
        assert courier_data["status_code"] == 201
        assert courier_data["response_text"] == '{"ok":true}'


    @allure.title('Проверка кода и текста ответа при создании двух одинаковых курьеров')
    @allure.description('Дважды создаём курьера, проверяем код и текст ответа и удаляем курьера')
    def test_registration_two_courier(self, courier):         
        response = requests.post(f'{Urls.scooter_praktikum}{Endpoints.create_courier}', data=(courier))
        assert response.status_code == 409
        assert response_text_for_registration_two_courier in response.text


    @allure.title('Проверка кода ответа при создании курьера без заполнения обязательных полей Login и Password')
    @allure.description('Отправляем запрос на создание курьера не заполняя обязательные полея Login и Password')
    @pytest.mark.parametrize('courier_data', [DataCourierInv.no_login, DataCourierInv.no_password])
    def test_courier_registration_without_data_failed(self, courier_data):
        response = requests.post(f'{Urls.scooter_praktikum}{Endpoints.create_courier}', data=courier_data)
        assert response.status_code == 400
        assert response_text_for_courier_registration_without_data_failed in response.text
