import configparser
import os

config = configparser.ConfigParser()

config_path = os.path.join(
    os.path.dirname(__file__),
    "config.ini"
)

config.read(config_path)


def get_config(section, key):
    return config.get(section, key)

def get_boolean_config(section, key):
    return config.getboolean(section, key)


def get_app_package():
    # APP_PACKAGE (environment) overrides config.ini, e.g. for the BrowserStack
    # build whose applicationId differs from the local/CI demo app.
    return os.getenv("APP_PACKAGE") or config.get("android", "app_package")


def rid(resource_name):
    # Full Android resource id for the app under test: <package>:id/<name>
    return f"{get_app_package()}:id/{resource_name}"