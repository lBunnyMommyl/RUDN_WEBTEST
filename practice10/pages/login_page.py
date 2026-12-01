from selenium.webdriver.common.by import By
from practice10.pages.base_page import BasePage


class LoginPage(BasePage):

    URL = "https://www.saucedemo.com/"

    USERNAME_INPUT = (
    By.ID,
    "nonexistent"
    )

    PASSWORD_INPUT = (
        By.ID,
        "password"
    )

    LOGIN_BUTTON = (
        By.ID,
        "login-button"
    )

    def open(self):
        self.driver.get(self.URL)
        return self

    def login(self, username, password):

        self.type_text(
            self.USERNAME_INPUT,
            username
        )

        self.type_text(
            self.PASSWORD_INPUT,
            password
        )

        self.click(
            self.LOGIN_BUTTON
        )

        return self