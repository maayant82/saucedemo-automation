from playwright.sync_api import Page


class InventoryPage:
    """דף המוצרים של SauceDemo, הדף שמגיעים אליו אחרי התחברות מוצלחת"""

    URL = "https://www.saucedemo.com/inventory.html"

    def __init__(self, page: Page):
        self.page = page
        # האלמנטים בדף (locators)
        self.title = page.locator(".title")
