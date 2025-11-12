from selenium.webdriver.common.by import By
from .base_page import BasePage

class HomePage(BasePage):
    username_field = (By.ID, "user-name")
    password_field = (By.ID, "password")
    login_button = (By.ID, "login-button")

    def login(self, username="standard_user", password="secret_sauce"):
        self.enter_text(self.username_field, username)
        self.enter_text(self.password_field, password)
        self.click(self.login_button)
