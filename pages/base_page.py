from playwright.sync_api import Page


def parse_price(text: str) -> float:
    """Turn a price text such as '$29.99' or 'Total: $43.18' into a number (29.99, 43.18)."""
    return float(text.split("$")[1])


class BasePage:
    """Elements shared by every page after login (the header with the shopping cart icon)."""

    def __init__(self, page: Page):
        self.page = page
        # Shopping cart icon in the header, and the number badge on it
        self.cart_link = page.locator("[data-test='shopping-cart-link']")
        self.cart_badge = page.locator("[data-test='shopping-cart-badge']")

    def open_cart(self):
        """Click the shopping cart icon."""
        self.cart_link.click()
