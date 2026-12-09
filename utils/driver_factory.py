from appium import webdriver
import os
from appium.options.android import UiAutomator2Options

from config_reader import get_config, get_boolean_config


def _running_on_browserstack():
    # Set RUN_ON_BROWSERSTACK=true when launching through browserstack-sdk.
    # Unset (the default) keeps the original local behaviour unchanged.
    return os.getenv("RUN_ON_BROWSERSTACK", "false").strip().lower() == "true"


class DriverFactory:

    @staticmethod
    def get_driver():

        Android_automation = UiAutomator2Options()
        Android_automation.platform_name = get_config("android", "platform_name")
        Android_automation.automation_name = get_config("android", "automation_name")
        Android_automation.no_reset = get_boolean_config("android", "no_reset")

        if not _running_on_browserstack():
            # Local Appium: launch the app already installed on the device.
            Android_automation.device_name = os.getenv("ANDROID_DEVICE_NAME",get_config("android", "device_name"))
            Android_automation.app_package = get_config("android", "app_package")
            Android_automation.app_activity = get_config("android", "app_activity")

        server_url = get_config("appium", "server_url")

        driver = webdriver.Remote(server_url, options=Android_automation)

        return driver