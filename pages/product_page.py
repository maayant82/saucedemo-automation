import re

from playwright.sync_api import Page

from pages.base_page import BasePage, parse_price


class ProductPage(BasePage):
    """SauceDemo product details page: one product, opened by clicking it in the products list."""

    # The URL includes the product id, e.g. .../inventory-item.html?id=4
    URL_PATTERN = re.compile(r"https://www\.saucedemo\.com/inventory-item\.html\?id=\d+")

    def __init__(self, page: Page):
        super().__init__(page)
        # Page elements (locators).
        # The products list uses the same data-test names, and it can still be on screen for a moment
        # after clicking a product, so everything is looked up inside the details container only.
        details = page.locator(".inventory_details_container")
        self.name = details.locator("[data-test='inventory-item-name']")
        self.description = details.locator("[data-test='inventory-item-desc']")
        self.price = details.locator("[data-test='inventory-item-price']")
        self.image = details.locator("img")
        self.add_to_cart_button = page.locator("[data-test='add-to-cart']")
        self.remove_button = page.locator("[data-test='remove']")
        self.back_button = page.locator("[data-test='back-to-products']")

    def get_price(self) -> float:
        """The product's price as a number."""
        return parse_price(self.price.inner_text())

    def add_to_cart(self):
        """Click 'Add to cart'."""
        self.add_to_cart_button.click()

    def back_to_products(self):
        """Click 'Back to products'."""
        self.back_button.click()
