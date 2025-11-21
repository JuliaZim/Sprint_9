import allure
from page.base_page import BasePage
from locators import create_recipe_locators
from data import data



class CreateRecipePage(BasePage):
    @allure.step('Ожидаем видимости заголовка на странице создания рецепта')
    def wait_header_visible(self):
        self.wait_for_element_to_be_visible(create_recipe_locators.CREATE_RECIPE_HEADER)
    
    @allure.step('Заполнить поле названия рецепта')
    def fill_recipe_name_input(self):
        self.send_keys_element(create_recipe_locators.RECIPE_NAME_INPUT, data.recipe_name)

    @allure.step('Найти ингредиент и заполнить поле ингредиент')
    def find_ingredient(self):
        self.click_element(create_recipe_locators.INGREDIENT_INPUT)
        self.send_keys_element(create_recipe_locators.INGREDIENT_INPUT, 'а')
        self.wait_for_element_to_be_clickable(create_recipe_locators.INGREDIENT)
        self.click_element(create_recipe_locators.INGREDIENT)

    @allure.step('Заполнить количество ингредиента')
    def fill_quantity_ingredient(self):
        self.wait_for_element_to_be_clickable(create_recipe_locators.QUANTITY_INGREDIENT_INPUT)
        self.click_element(create_recipe_locators.QUANTITY_INGREDIENT_INPUT)
        self.send_keys_element(create_recipe_locators.QUANTITY_INGREDIENT_INPUT, data.random_number)
    
    @allure.step('Нажать кнопку Добавить ингредиент')
    def add_ingredient(self):
        self.click_element(create_recipe_locators.ADD_INGREDIENT_BUTTON)

    @allure.step('Добавить ингредиент в рецепт')
    def fill_ingredient(self):
        self.find_ingredient()
        self.fill_quantity_ingredient()
        self.add_ingredient()

    @allure.step('Заполнить поле Время приготовления')
    def fill_cook_time_input(self):
        self.click_element(create_recipe_locators.TIME_COOK_INPUT)
        self.send_keys_element(create_recipe_locators.TIME_COOK_INPUT, data.random_number)

    @allure.step('Заполнить поле Описание')
    def fill_description(self):
        self.click_element(create_recipe_locators.DESCRIPTION_RECIPE_INPUT)
        self.send_keys_element(create_recipe_locators.DESCRIPTION_RECIPE_INPUT, data.description_text)
    
    @allure.step('Выбрать изображение для рецепта')
    def fill_image(self):
        self.send_keys_element(create_recipe_locators.SELECT_FILE_INPUT, data.path)

    @allure.step('Нажать на кнопку создать рецепт')
    def click_create_recipe_btn(self):
        self.wait_for_element_to_be_clickable(create_recipe_locators.CREATE_RECIPE_BUTTON_IN_FORM)
        self.click_element(create_recipe_locators.CREATE_RECIPE_BUTTON_IN_FORM)

    @allure.step('Заполнить форму рецепта')
    def fill_recipe_form(self):
        self.fill_recipe_name_input()
        self.fill_ingredient()
        self.fill_cook_time_input()
        self.fill_description()
        self.fill_image()