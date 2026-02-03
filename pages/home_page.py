from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class HomePage(BasePage):
    ADD_TO_CART = (By.XPATH, "//a[text()='Add to basket']")
    CART_MENU = (By.ID, "wpmenucartli")
    GOOGLE_ADS = (By.ID,"g.down")

    def add_product_to_cart(self):
        self.click(self.ADD_TO_CART)


    def open_cart(self):
        self.click(self.CART_MENU)
