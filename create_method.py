import requests
import random
import string
import json

from endpoints import Endpoints
# метод регистрации нового курьера возвращает список из логина и пароля
# если регистрация не удалась, возвращает пустой список
class NewCourier():
    @staticmethod
    def register_new_courier_and_return_data():
        # метод генерирует строку, состоящую только из букв нижнего регистра, в качестве параметра передаём длину строки
        def generate_random_string(length):
            letters = string.ascii_lowercase
            random_string = ''.join(random.choice(letters) for i in range(length))
            return random_string


        # генерируем логин, пароль и имя курьера
        login = generate_random_string(10)
        password = generate_random_string(10)
        first_name = generate_random_string(10)

        # собираем тело запроса
        payload = {
            "login": login,
            "password": password,
            "firstName": first_name
        }

        # отправляем запрос на регистрацию курьера и сохраняем ответ в переменную response
        response = requests.post('https://qa-scooter.praktikum-services.ru/api/v1/courier', data=payload)

        
        data_courier = {
        "login": login,
        "password": password,
        "firstName": first_name,
        "status_code": response.status_code,
        "response_text": response.text
    }
        # возвращаем словарь
        return data_courier

    # Вход в аккаунт курьера
    @staticmethod
    def login_courier(data_abaut_courier):
        response = requests.post(f'https://qa-scooter.praktikum-services.ru/{Endpoints.login_courier}', data=data_abaut_courier)
        id = str(response.json()["id"])
        return {"id": id, "response_text": response.text, "status_code": response.status_code}#########################################


    # Удаление курьера
    @staticmethod
    def deletion_courier(id):
        response = requests.delete(f'https://qa-scooter.praktikum-services.ru/{Endpoints.delete_courier}{id}')
        return {"response_text": response.text, "status_code": response.status_code}
    

class DataCourierInv():
    # Данные о курьере без логина
    def generate_data_courier_without_login():
        data = NewCourier.register_new_courier_and_return_data()
        data["login"] = ""
        data_courier_without_login = json.dumps(data)
        return data_courier_without_login
    


    # Данные о курьере без пароля
    def generate_data_courier_without_password():
        data = NewCourier.register_new_courier_and_return_data()
        data["password"] = ""
        data_courier_without_password = json.dumps(data)
        return data_courier_without_password
    
    no_login = generate_data_courier_without_login()
    no_password = generate_data_courier_without_password()


    
    data_order = {
        "firstName": "Иван",
        "lastName": "Иванов",
        "address": "г.Москва",
        "metroStation": 1,
        "phone": "+7 800 123 1234",
        "rentTime": 4,
        "deliveryDate": "2025-06-21",
        "comment": "Комментарий",
    }