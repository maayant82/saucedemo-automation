from playwright.sync_api import Page


class InventoryPage:
    """SauceDemo products page: the page shown after a successful login."""

    URL = "https://www.saucedemo.com/inventory.html"

    def __init__(self, page: Page):
        self.page = page
        # Page elements (locators)
        self.title = page.locator(".title")
