from playwright.sync_api import Page, expect

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage

# Error messages displayed by the site
WRONG_CREDENTIALS_ERROR = "Epic sadface: Username and password do not match any user in this service"
USERNAME_REQUIRED_ERROR = "Epic sadface: Username is required"
PASSWORD_REQUIRED_ERROR = "Epic sadface: Password is required"
LOCKED_OUT_ERROR = "Epic sadface: Sorry, this user has been locked out."


def test_login_with_standard_user(page: Page):
    login_page = LoginPage(page)
    inventory_page = InventoryPage(page)

    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    expect(page).to_have_url(InventoryPage.URL)
    expect(inventory_page.title).to_have_text("Products")


# ---------- Negative tests: login attempts that should fail ----------

def check_login_error(login_page: LoginPage, expected_message: str):
    """Helper: verify the expected error message is shown and the user stays on the login page."""
    expect(login_page.error_message).to_have_text(expected_message)
    expect(login_page.page).to_have_url(LoginPage.URL)


def test_login_with_wrong_password(page: Page):
    login_page = LoginPage(page)
    login_page.open()
    login_page.login("standard_user", "wrong_password")
    check_login_error(login_page, WRONG_CREDENTIALS_ERROR)


def test_login_with_non_existing_user(page: Page):
    login_page = LoginPage(page)
    login_page.open()
    login_page.login("no_such_user", "secret_sauce")
    check_login_error(login_page, WRONG_CREDENTIALS_ERROR)


def test_login_with_empty_username(page: Page):
    login_page = LoginPage(page)
    login_page.open()
    login_page.login("", "secret_sauce")
    check_login_error(login_page, USERNAME_REQUIRED_ERROR)


def test_login_with_empty_password(page: Page):
    login_page = LoginPage(page)
    login_page.open()
    login_page.login("standard_user", "")
    check_login_error(login_page, PASSWORD_REQUIRED_ERROR)


def test_login_with_locked_out_user(page: Page):
    login_page = LoginPage(page)
    login_page.open()
    login_page.login("locked_out_user", "secret_sauce")
    check_login_error(login_page, LOCKED_OUT_ERROR)


def test_login_with_special_characters(page: Page):
    login_page = LoginPage(page)
    login_page.open()
    login_page.login("!@#$%^&*()<>'\"", "!@#$%^&*()<>'\"")
    check_login_error(login_page, WRONG_CREDENTIALS_ERROR)
