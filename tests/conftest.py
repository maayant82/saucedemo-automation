import pytest
from playwright.sync_api import Page

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage


@pytest.fixture
def inventory_page(page: Page) -> InventoryPage:
    """Log in as standard_user and return the products page.

    Any test that asks for `inventory_page` starts already logged in.
    """
    login_page = LoginPage(page)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")
    return InventoryPage(page)
