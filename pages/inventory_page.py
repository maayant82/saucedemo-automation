from playwright.sync_api import Locator, Page

from pages.base_page import BasePage, parse_price


class InventoryPage(BasePage):
    """SauceDemo products page: the page shown after a successful login."""

    URL = "https://www.saucedemo.com/inventory.html"

    def __init__(self, page: Page):
        super().__init__(page)
        # Page elements (locators)
        self.title = page.locator("[data-test='title']")
        self.items = page.locator("[data-test='inventory-item']")

    def item(self, name: str) -> Locator:
        """The product card whose name is exactly `name`."""
        return self.items.filter(
            has=self.page.locator("[data-test='inventory-item-name']").get_by_text(name, exact=True)
        )

    def add_to_cart(self, name: str):
        """Click 'Add to cart' on the given product."""
        self.item(name).get_by_role("button", name="Add to cart").click()

    def get_item_price(self, name: str) -> float:
        """The price shown on the given product's card."""
        return parse_price(self.item(name).locator("[data-test='inventory-item-price']").inner_text())
