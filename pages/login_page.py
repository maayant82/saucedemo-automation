from playwright.sync_api import Page


class LoginPage:
    """SauceDemo login page: everything the tests need to know about it lives here."""

    URL = "https://www.saucedemo.com/"

    def __init__(self, page: Page):
        self.page = page
        # Page elements (locators)
        self.username_input = page.locator("#user-name")
        self.password_input = page.locator("#password")
        self.login_button = page.locator("#login-button")
        self.error_message = page.locator("[data-test='error']")

    def open(self):
        """Open the login page."""
        self.page.goto(self.URL)

    def login(self, username: str, password: str):
        """Fill in the username and password, then click Login."""
        self.username_input.fill(username)
        self.password_input.fill(password)
        self.login_button.click()
