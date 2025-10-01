import pytest
from create_method import NewCourier


# фикстура для регистрации, входа в аккаунт и удаления курьера
@pytest.fixture()
def courier():
    create_courier = NewCourier().register_new_courier_and_return_data()
    login_create = NewCourier().login_courier(create_courier)
    yield create_courier
    NewCourier().deletion_courier(login_create["id"])

# фикстура для регистрации и авторизации курьера
@pytest.fixture()
def courier_delete():
    create_courier = NewCourier().register_new_courier_and_return_data()
    login_create = NewCourier().login_courier(create_courier)
    return login_create
    