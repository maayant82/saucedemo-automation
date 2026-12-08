import pytest
from playwright.sync_api import expect

from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.inventory_page import InventoryPage

# Products used in the tests (names exactly as shown on the site)
BACKPACK = "Sauce Labs Backpack"
BIKE_LIGHT = "Sauce Labs Bike Light"
BOLT_T_SHIRT = "Sauce Labs Bolt T-Shirt"


def start_checkout(inventory_page: InventoryPage, *products: str) -> CheckoutPage:
    """Helper: add the given products, open the cart and click Checkout."""
    for product in products:
        inventory_page.add_to_cart(product)
    inventory_page.open_cart()
    CartPage(inventory_page.page).checkout()
    return CheckoutPage(inventory_page.page)


def test_complete_purchase(inventory_page: InventoryPage):
    checkout_page = start_checkout(inventory_page, BACKPACK)

    checkout_page.fill_information("Maayan", "Taublid", "12345")
    expect(checkout_page.page).to_have_url(CheckoutPage.STEP_TWO_URL)
    checkout_page.finish()

    expect(checkout_page.page).to_have_url(CheckoutPage.COMPLETE_URL)
    expect(checkout_page.complete_header).to_have_text("Thank you for your order!")
    # After the order is placed, the cart is emptied
    expect(checkout_page.cart_badge).to_be_hidden()


@pytest.mark.parametrize(
    "first_name, last_name, postal_code, expected_error",
    [
        ("", "Taublid", "12345", "Error: First Name is required"),
        ("Maayan", "", "12345", "Error: Last Name is required"),
        ("Maayan", "Taublid", "", "Error: Postal Code is required"),
    ],
    ids=["missing first name", "missing last name", "missing postal code"],
)
def test_checkout_required_fields(inventory_page, first_name, last_name, postal_code, expected_error):
    checkout_page = start_checkout(inventory_page, BACKPACK)

    checkout_page.fill_information(first_name, last_name, postal_code)

    expect(checkout_page.error_message).to_have_text(expected_error)
    expect(checkout_page.page).to_have_url(CheckoutPage.STEP_ONE_URL)


def test_checkout_price_calculation(inventory_page: InventoryPage):
    products = [BACKPACK, BIKE_LIGHT, BOLT_T_SHIRT]
    # Remember the prices shown on the products page
    expected_prices = [inventory_page.get_item_price(product) for product in products]

    checkout_page = start_checkout(inventory_page, *products)
    checkout_page.fill_information("Maayan", "Taublid", "12345")

    # The overview lists the same prices as the products page
    assert checkout_page.get_item_prices() == expected_prices
    # Item total = sum of the item prices
    assert checkout_page.get_subtotal() == pytest.approx(sum(expected_prices))
    # Total = item total + tax
    assert checkout_page.get_total() == pytest.approx(checkout_page.get_subtotal() + checkout_page.get_tax())


def test_cancel_on_information_step_returns_to_cart(inventory_page: InventoryPage):
    checkout_page = start_checkout(inventory_page, BACKPACK, BIKE_LIGHT)

    checkout_page.cancel()

    cart_page = CartPage(checkout_page.page)
    expect(cart_page.page).to_have_url(CartPage.URL)
    expect(cart_page.item_names).to_have_text([BACKPACK, BIKE_LIGHT])


@pytest.mark.xfail(
    strict=True,
    reason="Finding: Cancel on the Overview step goes to the products page, not back to the cart. "
    "The items do stay in the cart.",
)
def test_cancel_on_overview_step_returns_to_cart(inventory_page: InventoryPage):
    checkout_page = start_checkout(inventory_page, BACKPACK, BIKE_LIGHT)
    checkout_page.fill_information("Maayan", "Taublid", "12345")

    checkout_page.cancel()

    cart_page = CartPage(checkout_page.page)
    expect(cart_page.page).to_have_url(CartPage.URL)
    expect(cart_page.item_names).to_have_text([BACKPACK, BIKE_LIGHT])


@pytest.mark.xfail(
    strict=True,
    reason="Finding: checkout is allowed with an empty cart. The user can go through every step "
    "and gets 'Thank you for your order!' for an order of $0.00.",
)
def test_checkout_with_empty_cart_is_blocked(inventory_page: InventoryPage):
    inventory_page.open_cart()
    cart_page = CartPage(inventory_page.page)
    expect(cart_page.items).to_have_count(0)

    cart_page.checkout()

    # Expected: with nothing in the cart, the user stays on the cart page
    expect(cart_page.page).to_have_url(CartPage.URL)
