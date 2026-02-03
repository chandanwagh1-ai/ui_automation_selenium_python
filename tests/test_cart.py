import pytest
from utils.driver_factory import get_driver
from pages.home_page import HomePage
from pages.cart_page import CartPage

@pytest.mark.positive
def test_add_and_remove_product():
    driver = get_driver()
    driver.get("https://practice.automationtesting.in/")
    home = HomePage(driver)
    cart = CartPage(driver)
    home.add_product_to_cart()
    home.open_cart()
    cart.remove_item()
    assert cart.is_cart_empty()
    # driver.quit()
