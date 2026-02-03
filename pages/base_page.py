from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def type(self, locator, value):
        element = self.wait.until(EC.visibility_of_element_located(locator))
        element.clear()
        element.send_keys(value)

    def get_text(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator)).text
    
    def remove_google_ads(self):
        """
        Removes Google ad iframes if present
        """
        ads = self.driver.find_elements(
            By.CSS_SELECTOR,
            "iframe#google_esf, iframe[id^='aswift'], iframe[src*='doubleclick']"
        )
    
        if ads:
            self.driver.execute_script("""
                document.querySelectorAll(
                    "iframe#google_esf, iframe[id^='aswift'], iframe[src*='doubleclick']"
                ).forEach(ad => ad.remove());
            """)

    def click(self, locator):
        self.remove_google_ads()

        element = self.wait.until(EC.presence_of_element_located(locator))
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block:'center'});", element
        )

        try:
            self.wait.until(EC.element_to_be_clickable(locator)).click()
        except ElementClickInterceptedException:
            self.driver.execute_script("arguments[0].click();", element)    