import pytest
from utils.driver_factory import get_driver
from pages.my_account_page import MyAccountPage
from pages.login_page import LoginPage

@pytest.mark.positive
def test_add_address():
    driver = get_driver()
    driver.get("https://practice.automationtesting.in/my-account/")
    login = LoginPage(driver)
    login.login("tester1547@gmail.com", "Tester@1234")
    account = MyAccountPage(driver)
    account.add_address("firstN","lastN","At address_001","8888888888","Pune","446676")
    assert account.is_address_saved()
    driver.quit()
