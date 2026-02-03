from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class CartPage(BasePage):
    REMOVE_ITEM = (By.CLASS_NAME, "remove")
    EMPTY_CART_MSG = (By.CLASS_NAME, "cart-empty")

    def remove_item(self):
        self.click(self.REMOVE_ITEM)

    def is_cart_empty(self):
        return "empty" in self.get_text(self.EMPTY_CART_MSG).lower()
