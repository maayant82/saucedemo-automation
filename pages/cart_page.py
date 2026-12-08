from playwright.sync_api import Locator, Page

from pages.base_page import BasePage, parse_price


class CartPage(BasePage):
    """SauceDemo shopping cart page."""

    URL = "https://www.saucedemo.com/cart.html"

    def __init__(self, page: Page):
        super().__init__(page)
        # Page elements (locators)
        self.items = page.locator("[data-test='inventory-item']")
        self.item_names = page.locator("[data-test='inventory-item-name']")
        self.checkout_button = page.locator("[data-test='checkout']")
        self.continue_shopping_button = page.locator("[data-test='continue-shopping']")

    def item(self, name: str) -> Locator:
        """The cart row whose product name is exactly `name`."""
        return self.items.filter(
            has=self.page.locator("[data-test='inventory-item-name']").get_by_text(name, exact=True)
        )

    def get_item_price(self, name: str) -> float:
        """The price shown in the cart for the given product."""
        return parse_price(self.item(name).locator("[data-test='inventory-item-price']").inner_text())

    def remove(self, name: str):
        """Click 'Remove' on the given product."""
        self.item(name).get_by_role("button", name="Remove").click()

    def checkout(self):
        """Click 'Checkout' to start the checkout process."""
        self.checkout_button.click()

    def continue_shopping(self):
        """Click 'Continue Shopping' to go back to the products page."""
        self.continue_shopping_button.click()
