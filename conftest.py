
import pytest
import allure

from utils.driver_factory import DriverFactory
from utils.logger import get_logger


logger = get_logger("AppiumDriver")


@pytest.fixture
def driver():

    logger.info("Starting Appium driver session")

    driver = DriverFactory.get_driver()

    yield driver

    logger.info("Closing Appium driver session")
    driver.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):

    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:

        driver = item.funcargs.get("driver")

        if driver:
            logger.error("Test failed: %s", item.name)

            screenshot = driver.get_screenshot_as_png()

            allure.attach(
                screenshot,
                name="Failure Screenshot",
                attachment_type=allure.attachment_type.PNG
            )
