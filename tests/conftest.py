import pytest
from playwright.sync_api import Page

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage

DEFAULT_USER = "standard_user"
PASSWORD = "secret_sauce"  # The same password works for every SauceDemo user


def pytest_addoption(parser):
    """Add the --user command line option."""
    parser.addoption(
        "--user",
        default=DEFAULT_USER,
        help=f"SauceDemo user to log in with in cart and checkout tests (default: {DEFAULT_USER})",
    )


def pytest_report_header(config):
    """Show the selected user at the top of every test run."""
    return f"saucedemo user: {config.getoption('--user')}"


@pytest.fixture
def username(request) -> str:
    """The user chosen with --user (standard_user if not given)."""
    return request.config.getoption("--user")


@pytest.fixture
def inventory_page(page: Page, username: str) -> InventoryPage:
    """Log in as the selected user and return the products page.

    Any test that asks for `inventory_page` starts already logged in.
    """
    login_page = LoginPage(page)
    login_page.open()
    login_page.login(username, PASSWORD)
    return InventoryPage(page)
