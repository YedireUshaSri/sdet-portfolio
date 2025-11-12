import random
import string
import datetime

class TestData:
    """Centralized static and dynamic test data for automation flows."""

    # Static default user details
    FIRST_NAME = "John"
    LAST_NAME = "Doe"
    POSTAL_CODE = "12345"

    # Example discount codes
    DISCOUNT_CODES = ["SAVE10", "OFFER15", "WELCOME20"]

    # Example shopping items (can be used as fallback if config.yaml not provided)
    DEFAULT_ITEMS = [
        "Sauce Labs Backpack",
        "Sauce Labs Bike Light",
        "Sauce Labs Bolt T-Shirt"
    ]

    @staticmethod
    def random_email():
        """Generate a random email for testing."""
        domain = random.choice(["gmail.com", "yahoo.com", "example.com"])
        prefix = ''.join(random.choices(string.ascii_lowercase + string.digits, k=8))
        return f"{prefix}@{domain}"

    @staticmethod
    def random_discount():
        """Return a random discount code."""
        return random.choice(TestData.DISCOUNT_CODES)

    @staticmethod
    def timestamp():
        """Return a unique timestamp for reports or logs."""
        return datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
