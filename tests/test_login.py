
from appium import webdriver
import pytest
from appium.options.android import UiAutomator2Options
from appium.webdriver.common.appiumby import AppiumBy

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages import *


@pytest.mark.smoke
def test_login(driver):
    login_page = LoginPage(driver)
    products_page = ProductsPage(driver)
    login_page.login("iram","daraksha")
    assert products_page.is_products_page_displayed()
   



