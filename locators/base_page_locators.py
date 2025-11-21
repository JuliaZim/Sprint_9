from selenium.webdriver.common.by import By

EXIT_BUTTON = (By.XPATH, "//a[text()='Выход']")
ENTER_BUTTON_IN_HEADER = (By.XPATH, "//a[text()='Войти']")
CREATE_ACC_BUTTON_IN_HEADER = (By.XPATH, "//a[text()='Создать аккаунт']")

EMAIL_INPUT = (By.NAME, "email")
PASSWORD_INPUT = (By.NAME, "password")

CREATE_RECIPE_BUTTON_IN_HEADER = (By.XPATH, "//a[text()='Создать рецепт']")
RECIPE_HEADER = (By.XPATH, "//h1[text()='Рецепты']")
