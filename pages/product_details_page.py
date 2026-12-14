from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage
import time


class ProductDetailsPage(BasePage):

    INCREASE_QUANTITY = (
        AppiumBy.ACCESSIBILITY_ID,
        "Increase item quantity"
    )

    ADD_TO_CART = (
        AppiumBy.ACCESSIBILITY_ID,
        "Tap to add product to cart"
    )

    def increase_quantity(self):
        # print(self.driver.page_source, flush=True)
        # self.logger.info("Current screen size: %s", self.driver.get_window_size())
        # self.logger.info("Current activity: %s", self.driver.current_activity)
        size = self.driver.get_window_size()

        # Scroll to make the quantity controls visible
        self.driver.swipe(
            size["width"] // 2,
            int(size["height"] * 0.78),
            size["width"] // 2,
            int(size["height"] * 0.26),
            800
        )
        
        time.sleep(1)

        # Locate the plus button AFTER scrolling
        button = self.find_element(self.INCREASE_QUANTITY)

        # Verify visibility
        assert button.is_displayed(), "Increase quantity button is not visible"

        # Click
        button.click()
        print("Plus button clicked successfully")
        # print("========== PAGE SOURCE AFTER CLICK ==========")
        # print(self.driver.page_source, flush=True)

    def add_to_cart(self):
        self.click(self.ADD_TO_CART)