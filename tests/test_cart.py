from playwright.sync_api import expect

from pages.cart_page import CartPage
from pages.inventory_page import InventoryPage

# Products used in the tests (names exactly as shown on the site)
BACKPACK = "Sauce Labs Backpack"
BIKE_LIGHT = "Sauce Labs Bike Light"
BOLT_T_SHIRT = "Sauce Labs Bolt T-Shirt"


def test_add_single_item_to_cart(inventory_page: InventoryPage):
    expected_price = inventory_page.get_item_price(BACKPACK)

    inventory_page.add_to_cart(BACKPACK)
    expect(inventory_page.cart_badge).to_have_text("1")

    inventory_page.open_cart()
    cart_page = CartPage(inventory_page.page)
    expect(cart_page.item_names).to_have_text([BACKPACK])
    assert cart_page.get_item_price(BACKPACK) == expected_price


def test_add_multiple_items_to_cart(inventory_page: InventoryPage):
    inventory_page.add_to_cart(BACKPACK)
    inventory_page.add_to_cart(BIKE_LIGHT)
    inventory_page.add_to_cart(BOLT_T_SHIRT)
    expect(inventory_page.cart_badge).to_have_text("3")

    inventory_page.open_cart()
    cart_page = CartPage(inventory_page.page)
    expect(cart_page.item_names).to_have_text([BACKPACK, BIKE_LIGHT, BOLT_T_SHIRT])


def test_remove_one_of_several_items(inventory_page: InventoryPage):
    inventory_page.add_to_cart(BACKPACK)
    inventory_page.add_to_cart(BIKE_LIGHT)
    inventory_page.add_to_cart(BOLT_T_SHIRT)
    inventory_page.open_cart()
    cart_page = CartPage(inventory_page.page)

    cart_page.remove(BIKE_LIGHT)

    expect(cart_page.item_names).to_have_text([BACKPACK, BOLT_T_SHIRT])
    expect(cart_page.cart_badge).to_have_text("2")


def test_remove_last_item_empties_cart(inventory_page: InventoryPage):
    inventory_page.add_to_cart(BACKPACK)
    inventory_page.open_cart()
    cart_page = CartPage(inventory_page.page)

    cart_page.remove(BACKPACK)

    expect(cart_page.items).to_have_count(0)
    expect(cart_page.cart_badge).to_be_hidden()


def test_cart_keeps_items_after_page_refresh(inventory_page: InventoryPage):
    inventory_page.add_to_cart(BACKPACK)
    inventory_page.add_to_cart(BIKE_LIGHT)
    inventory_page.open_cart()
    cart_page = CartPage(inventory_page.page)

    cart_page.page.reload()

    expect(cart_page.item_names).to_have_text([BACKPACK, BIKE_LIGHT])
    expect(cart_page.cart_badge).to_have_text("2")


def test_cart_keeps_items_after_navigating_away_and_back(inventory_page: InventoryPage):
    inventory_page.add_to_cart(BACKPACK)
    inventory_page.add_to_cart(BIKE_LIGHT)
    inventory_page.open_cart()
    cart_page = CartPage(inventory_page.page)

    # Leave the cart for the products page, then come back
    cart_page.continue_shopping()
    expect(cart_page.page).to_have_url(InventoryPage.URL)
    inventory_page.open_cart()

    expect(cart_page.item_names).to_have_text([BACKPACK, BIKE_LIGHT])
    expect(cart_page.cart_badge).to_have_text("2")
