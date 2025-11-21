from page.base_page import BasePage
from locators import recipe_page_locators
import allure

class RecipePage(BasePage):
    @allure.step('Ожидаем видимости карточки созданного рецепта')
    def wait_recipe_card_visible(self):
        return self.wait_for_element_to_be_visible(recipe_page_locators.RECIPE_CARD)
    
    @allure.step('Получаем имя созданного рецепта из карточки')
    def get_recipe_name(self):
        return self.find_element(recipe_page_locators.RECIPE_NAME).text
        