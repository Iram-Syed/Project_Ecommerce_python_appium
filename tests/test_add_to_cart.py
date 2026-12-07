from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.common.appiumby import AppiumBy

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages import *
import allure
import pytest

@allure.feature("Shopping Cart")
@allure.story("Add and Remove Product")
@allure.title("Verify adding and removing a product from cart")

@pytest.mark.regression
def test_add_to_cart(driver):
    products_page = ProductsPage(driver)
    product_details_page = ProductDetailsPage(driver)
    cart_page= CartPage(driver)
    products_page.select_first_product()
    product_details_page.increase_quantity()
    product_details_page.add_to_cart()
    cart_page.open_cart()
    cart_page.is_cart_product_displayed()
    assert cart_page.get_quantity() == 2
    cart_page.remove_item()
    assert cart_page.is_cart_empty()
  

