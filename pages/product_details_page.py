from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage


class ProductDetailsPage(BasePage):

    INCREASE_QUANTITY = (
        AppiumBy.ACCESSIBILITY_ID,
        "Increase item quantity"
    )

    ADD_TO_CART = (
        AppiumBy.ACCESSIBILITY_ID,
        "Tap to add product to cart"
    )

#    def increase_quantity(self):
    #   self.click(self.INCREASE_QUANTITY)

    def increase_quantity(self):
        self.logger.info("Current page source:")
        print(self.driver.page_source)
        self.click(self.INCREASE_QUANTITY)

    def add_to_cart(self):
        self.click(self.ADD_TO_CART)