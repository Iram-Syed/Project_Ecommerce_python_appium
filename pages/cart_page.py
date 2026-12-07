from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage


class CartPage(BasePage):

    CART_ICON = (
        AppiumBy.ID,
        "com.saucelabs.mydemoapp.android:id/cartIV"
    )

    PRODUCT_NAME = (
    AppiumBy.ID,
    "com.saucelabs.mydemoapp.android:id/titleTV"
    )

    REMOVE_ITEM = (
        AppiumBy.ID,
        "com.saucelabs.mydemoapp.android:id/removeBt"
    )

    QUANTITY = (
    AppiumBy.ID,
    "com.saucelabs.mydemoapp.android:id/noTV"
    )

    EMPTY_CART_MESSAGE = (
    AppiumBy.ID,
    "com.saucelabs.mydemoapp.android:id/noItemTitleTV"
)

    def get_quantity(self):
        return int(self.find_element(self.QUANTITY).text)
    
    def open_cart(self):
        self.click(self.CART_ICON)

    def remove_item(self):
        self.click(self.REMOVE_ITEM)

    def is_cart_product_displayed(self):
        return self.find_element(self.PRODUCT_NAME).is_displayed()

    def is_cart_empty(self):
        return self.find_element(self.EMPTY_CART_MESSAGE).is_displayed()

