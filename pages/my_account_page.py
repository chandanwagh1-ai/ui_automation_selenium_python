from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class MyAccountPage(BasePage):
    ADDRESS_MENU = (By.LINK_TEXT, "Addresses")
    EDIT_BILLING = (By.LINK_TEXT, "Edit")
    CITY = (By.ID, "billing_city")
    FIRST_NAME = (By.XPATH,"//input[@name='billing_first_name']")
    LAST_NAME = (By.XPATH,"//input[@name='billing_last_name']")
    ADDRESS = (By.XPATH,"//input[@placeholder='Street address']")
    PHONE = (By.CSS_SELECTOR,"#billing_phone")
    POSTAL_CODE = (By.CSS_SELECTOR,"#billing_postcode")
    SAVE = (By.NAME, "save_address")
    SUCCESS = (By.CLASS_NAME, "woocommerce-message")

    def add_address(self,first_name, last_name,address,phone, city,postal_code):
        self.click(self.ADDRESS_MENU)
        self.click(self.EDIT_BILLING)
        self.type(self.FIRST_NAME,first_name)
        self.type(self.LAST_NAME,last_name)
        self.type(self.ADDRESS,address)
        self.type(self.PHONE,phone)
        self.type(self.CITY, city)
        self.type(self.POSTAL_CODE,postal_code)
        self.click(self.SAVE)

    def is_address_saved(self):
        return "address changed" in self.get_text(self.SUCCESS).lower()
