import os
from pathlib import Path


import pytest
import allure
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from faker import Faker

from data import urls
from page.auth_page import AuthPage
from page.registration_page import RegistrationPage


def _running_in_docker() -> bool:
    return Path("/.dockerenv").exists()


@allure.step("Запускаем браузер")
@pytest.fixture(scope="function")
def driver():
    options = Options()
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--no-sandbox")

    selenoid_url = os.getenv("SELENOID_URL")

    if selenoid_url:
        # Запуск через Selenoid
        driver = webdriver.Remote(
            command_executor=selenoid_url,
            options=options,
        )
    else:
        if _running_in_docker():
            # В контейнере
            selenoid_url = "http://selenoid:4444/wd/hub"
            driver = webdriver.Remote(
                command_executor=selenoid_url,
                options=options,
            )
        else:
            # Локальный запуск
            driver = webdriver.Chrome(options=options)

    driver.get(urls.base_url)
    yield driver
    driver.quit()


@pytest.fixture(scope="function")
def fake():
    return Faker()


@pytest.fixture(scope="function")
def firstname(fake):
    return fake.first_name()


@pytest.fixture(scope="function")
def lastname(fake):
    return fake.last_name()


@pytest.fixture(scope="function")
def username(fake):
    return fake.user_name()


@pytest.fixture(scope="function")
def email(fake):
    return fake.email()


@pytest.fixture(scope="function")
def password(fake):
    return fake.password()


@pytest.fixture(scope="function")
def recipe_name(fake):
    return fake.name_female()


@allure.step("создать аккаунт")
@pytest.fixture(scope="function")
def create_acc(driver, firstname, lastname, username, email, password):
    auth_page = AuthPage(driver)
    auth_page.click_create_acc_btn()
    registration_page = RegistrationPage(driver)
    registration_page.fill_registration_form(
        firstname, lastname, username, email, password
    )
    registration_page.click_create_acc_btn()
    return username, password


@allure.step("Логин")
@pytest.fixture(scope="function")
def login(create_acc, driver):
    username, password = create_acc
    auth_page = AuthPage(driver)
    auth_page.wait_header_visible()
    auth_page.login(username, password)
