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

    # def increase_quantity(self):
    #     self.logger.info("Current page source:")
    #     print(self.driver.page_source)
    #     self.click(self.INCREASE_QUANTITY)

    def increase_quantity(self):
        print(self.driver.page_source, flush=True)

        self.logger.info("Current screen size: %s", self.driver.get_window_size())
        # self.logger.info("Current activity: %s", self.driver.current_activity)

        # self.driver.swipe(540, 1500, 540, 500, 800)
        size = self.driver.get_window_size()
        width = size["width"]
        height = size["height"]
        self.driver.swipe(width // 2,int(height * 0.78),width // 2,int(height * 0.26),800)

        print("========== PAGE SOURCE AFTER SCROLL ==========")
        print(self.driver.page_source, flush=True)

        self.click(self.INCREASE_QUANTITY)

    def add_to_cart(self):
        self.click(self.ADD_TO_CART)