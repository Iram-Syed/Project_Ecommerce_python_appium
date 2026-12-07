from appium import webdriver
import os
from appium.options.android import UiAutomator2Options

from config_reader import get_config, get_boolean_config


class DriverFactory:

    @staticmethod
    def get_driver():

        Android_automation = UiAutomator2Options()
        Android_automation.platform_name = get_config("android", "platform_name")
        Android_automation.automation_name = get_config("android", "automation_name")
        Android_automation.device_name = os.getenv("ANDROID_DEVICE_NAME",get_config("android", "device_name"))
        Android_automation.app_package = get_config("android", "app_package")
        Android_automation.app_activity = get_config("android", "app_activity")
        Android_automation.no_reset = get_boolean_config("android", "no_reset")

        server_url = get_config("appium", "server_url")

        driver = webdriver.Remote(server_url, options=Android_automation)

        return driver