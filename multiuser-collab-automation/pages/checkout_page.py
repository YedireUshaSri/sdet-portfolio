from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class CheckoutPage(BasePage):
    FIRST_NAME = (By.ID, "first-name")
    LAST_NAME = (By.ID, "last-name")
    POSTAL_CODE = (By.ID, "postal-code")
    CONTINUE_BUTTON = (By.ID, "continue")
    FINISH_BUTTON = (By.ID, "finish")
    DISCOUNT_FIELD = (By.ID, "discount-code")  # hypothetical
    APPLY_DISCOUNT = (By.ID, "apply-discount")  # hypothetical

    def __init__(self, driver, config):
        super().__init__(driver, config)

    def apply_discount(self, code):
        if code:
            try:
                self.send_keys(self.DISCOUNT_FIELD, code)
                self.click(self.APPLY_DISCOUNT)
            except:
                # Ignore if field doesn't exist
                pass

    def confirm_order(self):
        self.send_keys(self.FIRST_NAME, "John")
        self.send_keys(self.LAST_NAME, "Doe")
        self.send_keys(self.POSTAL_CODE, "12345")
        self.click(self.CONTINUE_BUTTON)
        self.click(self.FINISH_BUTTON)
