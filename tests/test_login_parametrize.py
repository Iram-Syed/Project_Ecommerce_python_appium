
import pytest
from pages import LoginPage, ProductsPage

@pytest.mark.regression
@pytest.mark.parametrize(
    "username, password, expected_result",
    [
        ("bob@example.com", "102030", "success"),
        ("alice@example.com", "102030", "failure")
    ]
)

def test_login_with_multiple_data(
    driver, username, password, expected_result
):

    login_page = LoginPage(driver)
    products_page = ProductsPage(driver)

    login_page.login(username, password)

    if expected_result == "success":
        assert products_page.is_products_page_displayed()

    else:
        assert login_page.is_login_error_displayed()
