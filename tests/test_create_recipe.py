import allure
from page.create_recipe_page import CreateRecipePage
from page.recipe_page import RecipePage
from page.main_page import MainPage
from data import data


class TestCreateRecipe:
    @allure.title('Проверка создания рецепта')
    @allure.feature('Создание рецепта')
    def test_create_recipe(self, login, driver):
        main_page = MainPage(driver)
        main_page.wait_header_visible()
        main_page.wait_create_recipe_btn_clickable()
        main_page.click_create_recipe_btn()
        create_recipe_page = CreateRecipePage(driver)
        create_recipe_page.wait_header_visible()
        create_recipe_page.fill_recipe_form()
        create_recipe_page.click_create_recipe_btn()
        recipe_page = RecipePage(driver)
        print(data.recipe_name, "из даты")
        assert recipe_page.wait_recipe_card_visible().is_displayed()
        assert recipe_page.get_recipe_name() == data.recipe_name


