import allure
import requests
from endpoints import Endpoints


class TestOrdersList:

    @allure.title('Проверка получения списка заказов')
    @allure.description('Получаем списки заказов и проверяем ответ')
    def test_list_orders(self):
        response = requests.get(f'https://qa-scooter.praktikum-services.ru{Endpoints.get_orders_list}')
        assert response.status_code == 200
        assert "track" in response.text
        