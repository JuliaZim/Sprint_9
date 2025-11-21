import allure
from page.base_page import BasePage
from locators import base_page_locators

class MainPage(BasePage):
    @allure.step('Ожидание кликабельности кнопки выхода')
    def wait_exit_button_clickable(self):
        return self.wait_for_element_to_be_clickable(base_page_locators.EXIT_BUTTON)
    
    @allure.step('Получить урл страницы')
    def get_main_url(self):
        return self.get_current_url()
    
    @allure.step('Ожидаем кликабельности кнопки создания рецепта в хэдере страницы')
    def wait_create_recipe_btn_clickable(self):
        self.wait_for_element_to_be_clickable(base_page_locators.CREATE_RECIPE_BUTTON_IN_HEADER)

    @allure.step('Кликнуть на кнопку Создать рецепт в хэдере страницы')
    def click_create_recipe_btn(self):
        self.click_element(base_page_locators.CREATE_RECIPE_BUTTON_IN_HEADER)
    
    @allure.step('Ожидаем видимости заголовка страницы Рецепты')
    def wait_header_visible(self):
        self.wait_for_element_to_be_visible(base_page_locators.RECIPE_HEADER)