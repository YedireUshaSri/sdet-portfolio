import time
import threading
import logging
import os
import yaml
from selenium import webdriver
from selenium.webdriver.common.by import By

# ================== Logger Setup ==================
logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")
logger = logging.getLogger()

# ================== Load Config ==================
config_file_path = r"C:\Users\USHA SRI\PycharmProjects\pythonProjects\multiuser-collab-automation\config\config.yaml"
if not os.path.exists(config_file_path):
    raise FileNotFoundError(f"Config file not found at {config_file_path}")

with open(config_file_path, "r") as f:
    config = yaml.safe_load(f)

site_url = config["site_url"]
delay = config["delays"]["action_delay"]
chrome_items = config["items"]["chrome_user"]
firefox_items = config["items"]["firefox_user"]

# ================== Helper ==================
def highlight_element(driver, element, color="red", duration=2):
    """Highlight a web element for visualization."""
    driver.execute_script("arguments[0].scrollIntoView({behavior: 'smooth', block: 'center'});", element)
    driver.execute_script("arguments[0].style.border='4px solid {}'".format(color), element)
    time.sleep(duration)
    driver.execute_script("arguments[0].style.border=''", element)

# ================== Browser Flow ==================
def run_browser(browser_name, items):
    logger.info(f"🚀 Starting session for {browser_name.upper()} user...")

    driver = webdriver.Chrome() if browser_name.lower() == "chrome" else webdriver.Firefox()
    driver.maximize_window()
    driver.get(site_url)
    time.sleep(delay * 2)

    # ===== Login =====
    try:
        user_field = driver.find_element(By.ID, "user-name")
        password_field = driver.find_element(By.ID, "password")
        login_button = driver.find_element(By.ID, "login-button")

        highlight_element(driver, user_field, "blue")
        user_field.send_keys("standard_user")
        highlight_element(driver, password_field, "blue")
        password_field.send_keys("secret_sauce")
        highlight_element(driver, login_button, "green")
        login_button.click()

        logger.info(f"{browser_name}: Logged in")
        time.sleep(delay * 2)
    except Exception as e:
        logger.error(f"{browser_name}: Login failed: {e}")

    # ===== Add items to cart =====
    for item in items:
        try:
            item_card = driver.find_element(By.XPATH, f"//div[text()='{item}']/ancestor::div[@class='inventory_item']")
            add_button = item_card.find_element(By.TAG_NAME, "button")
            highlight_element(driver, item_card, "orange")
            add_button.click()
            logger.info(f"{browser_name}: Added '{item}' to cart 🛒")
            time.sleep(delay * 2)
        except Exception as e:
            logger.error(f"{browser_name}: Failed to add '{item}': {e}")

    # ===== Open Cart =====
    try:
        cart_link = driver.find_element(By.CLASS_NAME, "shopping_cart_link")
        highlight_element(driver, cart_link, "purple")
        cart_link.click()
        logger.info(f"{browser_name}: Opened cart")
        time.sleep(delay * 3)

        cart_items = driver.find_elements(By.CLASS_NAME, "cart_item")
        for ci in cart_items:
            highlight_element(driver, ci, "yellow", duration=2)
    except Exception as e:
        logger.error(f"{browser_name}: Failed to open cart: {e}")

    # ===== Checkout =====
    try:
        checkout_button = driver.find_element(By.ID, "checkout")
        highlight_element(driver, checkout_button, "green")
        checkout_button.click()
        time.sleep(delay * 2)

        first_name = driver.find_element(By.ID, "first-name")
        last_name = driver.find_element(By.ID, "last-name")
        postal_code = driver.find_element(By.ID, "postal-code")
        continue_button = driver.find_element(By.ID, "continue")
        finish_button = driver.find_element(By.ID, "finish")

        highlight_element(driver, first_name, "blue")
        first_name.send_keys("Test")
        highlight_element(driver, last_name, "blue")
        last_name.send_keys("User")
        highlight_element(driver, postal_code, "blue")
        postal_code.send_keys("12345")
        highlight_element(driver, continue_button, "green")
        continue_button.click()
        time.sleep(delay * 3)

        overview_items = driver.find_elements(By.CLASS_NAME, "cart_item")
        for oi in overview_items:
            highlight_element(driver, oi, "pink", duration=2)

        highlight_element(driver, finish_button, "red")
        finish_button.click()
        logger.info(f"{browser_name}: ✅ Checkout completed")
        time.sleep(delay * 3)
    except Exception as e:
        logger.error(f"{browser_name}: Checkout failed: {e}")

    driver.quit()
    logger.info(f"{browser_name}: Browser closed")

# ================== Run Parallel Browsers ==================
def test_multiuser_shopping_parallel():
    threads = [
        threading.Thread(target=run_browser, args=("Chrome", chrome_items)),
        threading.Thread(target=run_browser, args=("Firefox", firefox_items))
    ]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    logger.info("🏁 Both users completed their shopping flows successfully.")

# ================== Execute ==================
if __name__ == "__main__":
    test_multiuser_shopping_parallel()
