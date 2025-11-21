import allure
from page.base_page import BasePage
from locators import auth_page_locators
from locators import base_page_locators

class AuthPage(BasePage):
    @allure.step('Нажать кнопку Создать аккаунт')
    def click_create_acc_btn(self):
        self.wait_for_element_to_be_clickable(base_page_locators.CREATE_ACC_BUTTON_IN_HEADER)
        self.click_element(base_page_locators.CREATE_ACC_BUTTON_IN_HEADER)

    @allure.step('Ожидаем заголовок "Войти на сайт"')
    def wait_header_visible(self):
        return self.wait_for_element_to_be_visible(auth_page_locators.AUTH_HEADER)
    
    @allure.step('Получаем урл страницы входа')
    def get_auth_url(self):
        return self.get_current_url()
    
    @allure.step('Ждем кликабельности поля ввода Email на странице авторизации')
    def wait_input_email_clickable(self):
        self.wait_for_element_to_be_clickable(base_page_locators.EMAIL_INPUT)

    @allure.step('Ожидаем кликабельность поля ввода Password на странице авторизации')
    def wait_password_input_clickable(self):
        self.wait_for_element_to_be_clickable(base_page_locators.PASSWORD_INPUT)

    @allure.step('Ожидаем кликабельность кнопки входа')
    def wait_enter_btn_clickable(self):
        self.wait_for_element_to_be_clickable(auth_page_locators.ENTER_BUTTON_IN_FORM)
    
    @allure.step('Заполнить поле email на странице авторизации')
    def fill_email_input(self, username):
        self.click_element(base_page_locators.EMAIL_INPUT)
        self.send_keys_element(base_page_locators.EMAIL_INPUT, username)

    @allure.step('Заполнить поле password на странице авторизации')
    def fill_password_input(self, password):
        self.click_element(base_page_locators.PASSWORD_INPUT)
        self.send_keys_element(base_page_locators.PASSWORD_INPUT, password)

    @allure.step('Нажать кнопку входа')
    def click_enter_btn(self):
        self.click_element(auth_page_locators.ENTER_BUTTON_IN_FORM)

    @allure.step('Логинимся')
    def login(self, email, username):
        self.wait_input_email_clickable()
        self.fill_email_input(email)
        self.wait_password_input_clickable()
        self.fill_password_input(username)
        self.wait_enter_btn_clickable()
        self.click_enter_btn()