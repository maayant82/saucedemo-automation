from playwright.sync_api import Page


def parse_price(text: str) -> float:
    """Turn a price text such as '$29.99' or 'Total: $43.18' into a number (29.99, 43.18)."""
    return float(text.split("$")[1])


class BasePage:
    """Elements shared by every page after login: the header with the shopping cart icon,
    the side menu opened by the menu (hamburger) button, and the social media links in the footer."""

    def __init__(self, page: Page):
        self.page = page
        # Shopping cart icon in the header, and the number badge on it
        self.cart_link = page.locator("[data-test='shopping-cart-link']")
        self.cart_badge = page.locator("[data-test='shopping-cart-badge']")

        # Side menu: the button that opens it, and its links
        self.menu_button = page.locator("#react-burger-menu-btn")
        self.about_link = page.locator("[data-test='about-sidebar-link']")
        self.logout_link = page.locator("[data-test='logout-sidebar-link']")
        self.reset_app_state_link = page.locator("[data-test='reset-sidebar-link']")

        # Social media links in the footer (the site shows Twitter under its new name, X)
        self.twitter_link = page.locator("[data-test='social-x']")
        self.facebook_link = page.locator("[data-test='social-facebook']")
        self.linkedin_link = page.locator("[data-test='social-linkedin']")

    def open_cart(self):
        """Click the shopping cart icon."""
        self.cart_link.click()

    # ----- Side menu -----

    def open_menu(self):
        """Click the menu (hamburger) button to open the side menu."""
        self.menu_button.click()

    def logout(self):
        """Open the side menu and click 'Logout'."""
        self.open_menu()
        self.logout_link.click()

    def reset_app_state(self):
        """Open the side menu and click 'Reset App State'."""
        self.open_menu()
        self.reset_app_state_link.click()
