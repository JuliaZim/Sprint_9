from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
import allure


class BasePage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 7)

    # Общие действия с элементами

    def wait_for_element_to_be_clickable(self, locator):
        return self.wait.until(EC.element_to_be_clickable(locator))

    def wait_for_element_to_be_visible(self, locator):
        # self.wait_overlay_gone()
        return self.wait.until(EC.visibility_of_element_located(locator))

    def find_element(self, locator):
        return self.driver.find_element(*locator)

    def click_element(self, locator):
        # self.wait_overlay_gone()
        el = self.wait_for_element_to_be_clickable(locator)
        el.click()

    def send_keys_element(self, locator, value):
        return self.find_element(locator).send_keys(value)


    def get_current_url(self):
        return self.driver.current_url

    @allure.step('Рефреш')
    def refresh(self):
        self.driver.refresh()
