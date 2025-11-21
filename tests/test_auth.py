import allure
from page.auth_page import AuthPage
from page.main_page import MainPage
from data import data



class TestAuth:
    @allure.title('Проверка атворизации созданным пользователем')
    @allure.feature('Логин')
    def test_login(self, create_acc, driver):
        username, password = create_acc
        auth_page = AuthPage(driver)
        auth_page.wait_header_visible()
        auth_page.login(username, password)
        main_page = MainPage(driver)
        assert main_page.wait_exit_button_clickable().is_displayed()
        assert data.main_path_exp in main_page.get_main_url()
