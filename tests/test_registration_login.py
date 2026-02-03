import pytest
from utils.driver_factory import get_driver
from pages.login_page import LoginPage

@pytest.mark.negative
def test_login_with_invalid_credentials():
    driver = get_driver()
    driver.get("https://practice.automationtesting.in/my-account/")
    login = LoginPage(driver)
    login.login("invalid@test.com", "wrongpass")
    assert "error" in login.get_error().lower()
    driver.quit()
