import time
from selenium.webdriver.common.by import By

class BasePage:
    def __init__(self, driver, config):
        self.driver = driver
        self.config = config
        self.delay = self.config["delays"]["action_delay"]

    def visit(self, url):
        self.driver.get(url)
        time.sleep(self.delay)

    def click(self, by_locator):
        self.driver.find_element(*by_locator).click()
        time.sleep(self.delay)

    def send_keys(self, by_locator, text):
        self.driver.find_element(*by_locator).clear()
        self.driver.find_element(*by_locator).send_keys(text)
        time.sleep(self.delay)

    def get_text(self, by_locator):
        return self.driver.find_element(*by_locator).text
