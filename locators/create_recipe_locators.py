from selenium.webdriver.common.by import By

#Инпуты
CREATE_RECIPE_HEADER = (By.XPATH, "//h1[text()='Создание рецепта']")
RECIPE_NAME_INPUT = (By.XPATH, "//div[text()='Название рецепта']/following-sibling::input")
INGREDIENT_INPUT = (By.XPATH, "//div[text()='Ингредиенты']/following-sibling::input")
QUANTITY_INGREDIENT_INPUT = (
    By.CSS_SELECTOR,
    "input.styles_inputField__3eqTj.styles_ingredientsAmountValue__2matT"
)
TIME_COOK_INPUT = (By.XPATH, "//div[text()='Время приготовления']/following-sibling::input")
DESCRIPTION_RECIPE_INPUT = (By.XPATH, "//div[text()='Описание рецепта']/following-sibling::textarea")

INGREDIENT = (By.XPATH, "//div[@class='styles_container__3ukwm']/div[1]")
ADD_INGREDIENT_BUTTON = (By.XPATH, "//div[text()='Добавить ингредиент']")
SELECT_FILE_INPUT = (By.XPATH, '//input[@type="file"]')

CREATE_RECIPE_BUTTON_IN_FORM = (By.XPATH, "//button[text()='Создать рецепт']")

