import random
import time
import unittest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options


class ProductPageTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        options = Options()
        options.add_argument("--window-size=1200,900")

        cls.driver = webdriver.Chrome(options=options)
        cls.driver.implicitly_wait(5)

    def setUp(self):
        self.driver.get("file:///D:/Semester%203/Testing/products.html")
        # Reset cart state
        self.driver.execute_script("cart = {}; updateCart();")

    def test_products_are_displayed(self):
        products = self.driver.find_elements(By.CSS_SELECTOR, ".product")
        self.assertEqual(len(products), 3, "There should be 3 products displayed")

    def test_normal_user_add_behavior(self):
        add_buttons = self.driver.find_elements(By.CSS_SELECTOR, ".add-to-cart")
        add_message = self.driver.find_element(By.ID, "add-message")

        # Simulate normal user: add products randomly with delays
        for _ in range(8):  # Add 8 items like a user browsing
            button = random.choice(add_buttons)
            button.click()
            time.sleep(random.uniform(0.5, 2.0))  # Random delay like user thinking

            # Wait a bit for message to appear
            time.sleep(0.5)
            # Check for success message (it might have disappeared, so check if it was there)
            # Since it disappears after 2s, we check immediately after click + delay

        # Verify cart has items
        cart_items = self.driver.find_element(By.ID, "cart-items")
        self.assertNotEqual(cart_items.text.strip(), "", "Cart should have items")

    def test_cart_limit_unsuccessful_add(self):
        add_buttons = self.driver.find_elements(By.CSS_SELECTOR, ".add-to-cart")
        add_message = self.driver.find_element(By.ID, "add-message")

        # First, fill cart to limit (10 items)
        for _ in range(10):
            add_buttons[0].click()  # Add same product 10 times
            time.sleep(0.1)

        # Now try to add one more - should fail
        add_buttons[0].click()
        # Check immediately for unsuccessful message
        self.assertIn("addition unsuccessful", add_message.text)

    @classmethod
    def tearDownClass(cls):
        time.sleep(20)
        cls.driver.quit()


if __name__ == "__main__":
    unittest.main()