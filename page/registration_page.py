import allure
from page.base_page import BasePage
from locators import registration_page_locators, base_page_locators

class RegistrationPage(BasePage):
    @allure.step('Ожидаем кликабельности поля Имя')
    def wait_first_name_input_clickable(self):
        self.wait_for_element_to_be_clickable(registration_page_locators.FIRSTNAME_INPUT)

    @allure.step('Заполнить поле Имя')
    def fill_first_name_input(self, firstname):
        self.send_keys_element(registration_page_locators.FIRSTNAME_INPUT, firstname)

    @allure.step('Заполнить поле Фамилия')
    def fill_last_name_input(self, lastname):
        self.send_keys_element(registration_page_locators.LASTNAME_INPUT, lastname)

    @allure.step('Заполнить имя никнейм')
    def fill_username_input(self, username):
        self.send_keys_element(registration_page_locators.USERNAME_INPUT, username)


    @allure.step('Заполнить поле email')    
    def fill_email_input(self, email):
        self.send_keys_element(base_page_locators.EMAIL_INPUT, email)

    @allure.step('Заполнить поле пароль')
    def fill_password_input(self, password):
        self.send_keys_element(base_page_locators.PASSWORD_INPUT, password)

    @allure.step('Заполнить форму регистрации')
    def fill_registration_form(self, firstname, lastname, username, email, password):
        self.wait_first_name_input_clickable()
        self.fill_first_name_input(firstname)
        self.fill_last_name_input(lastname)
        self.fill_username_input(username)
        self.fill_email_input(email)
        self.fill_password_input(password)
    
    @allure.step('Кликнуть на кнопку Создать аккаунт на форме регистрации')
    def click_create_acc_btn(self):
        self. wait_for_element_to_be_clickable(registration_page_locators.CREATE_ACC_BUTTON_IN_FORM)
        self.click_element(registration_page_locators.CREATE_ACC_BUTTON_IN_FORM)