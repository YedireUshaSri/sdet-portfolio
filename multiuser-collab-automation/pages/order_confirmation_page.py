from selenium.webdriver.common.by import By
from .base_page import BasePage

class OrderConfirmationPage(BasePage):
    success_message = (By.CLASS_NAME, "complete-header")

    def verify_order_success(self):
        message = self.get_text(self.success_message)
        print(f"🎉 Order Confirmation Message: '{message}'")
        assert "Thank you" in message or "dispatched" in message, "Order confirmation failed!"
