import allure
from page.auth_page import AuthPage
from page.registration_page import RegistrationPage
from data import data


class TestCreateAcc:
    @allure.title('Проверка создания аккаунта')
    @allure.feature('Регистрация')
    def test_create_acc(self, driver, firstname, lastname, username, email, password):
        auth_page = AuthPage(driver)
        auth_page.click_create_acc_btn()
        registration_page = RegistrationPage(driver)
        registration_page.fill_registration_form(firstname, lastname, username, email, password)
        registration_page.click_create_acc_btn()
        assert auth_page.wait_header_visible().is_displayed(), f"Заголовок 'Войти на сайт' не отображается"
        assert data.auth_path_exp in auth_page.get_auth_url(), f"URL не содержит {data.auth_path_exp}"

    