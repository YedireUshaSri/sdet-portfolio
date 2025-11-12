from selenium.webdriver.common.by import By
from .base_page import BasePage

class ProductPage(BasePage):
    add_to_cart_btn = "//div[text()='{}']/ancestor::div[@class='inventory_item']//button"

    def add_item_to_cart(self, item_name):
        self.driver.find_element(By.XPATH, self.add_to_cart_btn.format(item_name)).click()

    def go_to_cart(self):
        self.driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()
