from playwright.sync_api import Page


class LoginPage:
    """דף ההתחברות של SauceDemo: כל מה שהבדיקות צריכות לדעת עליו נמצא כאן"""

    URL = "https://www.saucedemo.com/"

    def __init__(self, page: Page):
        self.page = page
        # האלמנטים בדף (locators)
        self.username_input = page.locator("#user-name")
        self.password_input = page.locator("#password")
        self.login_button = page.locator("#login-button")
        self.error_message = page.locator("[data-test='error']")

    def open(self):
        """פתיחת דף ההתחברות"""
        self.page.goto(self.URL)

    def login(self, username: str, password: str):
        """מילוי שם משתמש וסיסמה ולחיצה על Login"""
        self.username_input.fill(username)
        self.password_input.fill(password)
        self.login_button.click()
