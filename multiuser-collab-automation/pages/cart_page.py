from selenium import webdriver
from selenium.webdriver.common.by import By
from pages.base_page import BasePage
import time

class CartPage(BasePage):
    ADD_TO_CART_BUTTON = "//button[contains(text(), '{}')]"
    CART_ICON = (By.ID, "shopping_cart_container")
    CHECKOUT_BUTTON = (By.ID, "checkout")

    def __init__(self, browser_name, config):
        if browser_name.lower() == "chrome":
            self.driver = webdriver.Chrome()
        else:
            self.driver = webdriver.Firefox()
        super().__init__(self.driver, config)

        # Login first
        self.login()

    def login(self):
        self.visit(self.config["url"])
        self.send_keys((By.ID, "user-name"), self.config["credentials"]["username"])
        self.send_keys((By.ID, "password"), self.config["credentials"]["password"])
        self.click((By.ID, "login-button"))

    def add_items_to_cart(self, items):
        for item in items:
            self.click((By.XPATH, self.ADD_TO_CART_BUTTON.format(item)))

    def review_cart(self):
        self.click(self.CART_ICON)
        self.click(self.CHECKOUT_BUTTON)
