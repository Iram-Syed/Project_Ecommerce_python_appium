from appium.webdriver.common.appiumby import AppiumBy
from .base_page import BasePage


class LoginPage(BasePage):

    MENU_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "View menu")
    LOGIN_MENU = (AppiumBy.ACCESSIBILITY_ID, "Login Menu Item")
    USERNAME = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/nameET")
    PASSWORD = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/passwordET")
    LOGIN_BUTTON = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/loginBtn")
    LOGIN_ERROR = (AppiumBy.ID,"com.saucelabs.mydemoapp.android:id/passwordErrorTV")

    def is_login_error_displayed(self):
        return self.find_element(self.LOGIN_ERROR).is_displayed()

    # def login(self, username, password):
    #     self.click(self.MENU_BUTTON)
    #     self.click(self.LOGIN_MENU)
    #     self.enter_text(self.USERNAME, username)
    #     self.enter_text(self.PASSWORD, password)
    #     self.click(self.LOGIN_BUTTON)

    def login(self, username, password):
        self.click(self.MENU_BUTTON)
        self.click(self.LOGIN_MENU)

        username_field = self.find_element(self.USERNAME)
        username_field.clear()
        username_field.send_keys(username)

        password_field = self.find_element(self.PASSWORD)
        password_field.clear()
        password_field.send_keys(password)

        self.logger.info("Entered login credentials")

        self.click(self.LOGIN_BUTTON)