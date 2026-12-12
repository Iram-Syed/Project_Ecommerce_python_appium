
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from utils.logger import get_logger


class BasePage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)
        self.logger = get_logger(self.__class__.__name__)

    def find_element(self, locator):
        self.logger.info("Finding element: %s", locator)

        element = self.wait.until(
            EC.visibility_of_element_located(locator)
        )

        self.logger.info("Found the element: %s", locator)

        return element

    def click(self, locator):
        self.logger.info("Waiting to click element: %s", locator)

        element = self.wait.until(
            EC.element_to_be_clickable(locator)
        )
        element.click()

        self.logger.info("Successfully clicked element: %s", locator)

    def enter_text(self, locator, text):
        self.logger.info("Entering text into element: %s", locator)

        element = self.find_element(locator)
        element.send_keys(text)

        self.logger.info("Entered the required text into element: %s", locator)
