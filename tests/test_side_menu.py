import pytest
from playwright.sync_api import expect

from pages.cart_page import CartPage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage

# Products used in the tests (names exactly as shown on the site)
BACKPACK = "Sauce Labs Backpack"
BIKE_LIGHT = "Sauce Labs Bike Light"

SAUCE_LABS_URL = "https://saucelabs.com/"


def test_about_link_points_to_sauce_labs(inventory_page: InventoryPage):
    # Only the link's address is checked: the test does not open the external site
    inventory_page.open_menu()

    expect(inventory_page.about_link).to_be_visible()
    expect(inventory_page.about_link).to_have_attribute("href", SAUCE_LABS_URL)


def test_logout_returns_to_login_page(inventory_page: InventoryPage):
    inventory_page.logout()

    login_page = LoginPage(inventory_page.page)
    expect(login_page.page).to_have_url(LoginPage.URL)
    expect(login_page.login_button).to_be_visible()


def test_products_page_is_blocked_after_logout(inventory_page: InventoryPage):
    inventory_page.logout()

    # Try to open the products page directly by its URL
    inventory_page.page.goto(InventoryPage.URL)

    login_page = LoginPage(inventory_page.page)
    expect(login_page.page).to_have_url(LoginPage.URL)
    expect(login_page.error_message).to_have_text(
        "Epic sadface: You can only access '/inventory.html' when you are logged in."
    )
    expect(inventory_page.items).to_have_count(0)


def test_reset_app_state_empties_cart(inventory_page: InventoryPage):
    inventory_page.add_to_cart(BACKPACK)
    inventory_page.add_to_cart(BIKE_LIGHT)
    expect(inventory_page.cart_badge).to_have_text("2")

    inventory_page.reset_app_state()

    expect(inventory_page.cart_badge).to_be_hidden()
    inventory_page.open_cart()
    cart_page = CartPage(inventory_page.page)
    expect(cart_page.items).to_have_count(0)


@pytest.mark.xfail(
    strict=True,
    reason="Finding: after Reset App State the cart is emptied, but the buttons of the products "
    "that were added still show 'Remove' instead of 'Add to cart'.",
)
def test_reset_app_state_resets_product_buttons(inventory_page: InventoryPage):
    inventory_page.add_to_cart(BACKPACK)
    inventory_page.add_to_cart(BIKE_LIGHT)
    expect(inventory_page.item_button(BACKPACK)).to_have_text("Remove")
    expect(inventory_page.item_button(BIKE_LIGHT)).to_have_text("Remove")

    inventory_page.reset_app_state()

    expect(inventory_page.item_button(BACKPACK)).to_have_text("Add to cart")
    expect(inventory_page.item_button(BIKE_LIGHT)).to_have_text("Add to cart")
