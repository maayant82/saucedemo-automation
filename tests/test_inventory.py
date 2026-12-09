from playwright.sync_api import expect

from pages.cart_page import CartPage
from pages.inventory_page import InventoryPage

BACKPACK = "Sauce Labs Backpack"
BIKE_LIGHT = "Sauce Labs Bike Light"
BOLT_T_SHIRT = "Sauce Labs Bolt T-Shirt"
NUMBER_OF_PRODUCTS = 6


def test_every_product_has_a_different_image(inventory_page: InventoryPage):
    expect(inventory_page.item_images).to_have_count(NUMBER_OF_PRODUCTS)

    image_srcs = inventory_page.get_image_srcs()

    # A set keeps only unique values: if two products share an image, the set is smaller
    assert len(set(image_srcs)) == NUMBER_OF_PRODUCTS, f"Image addresses are not unique: {image_srcs}"


def test_add_then_remove_from_products_page(inventory_page: InventoryPage):
    # Add: the button turns into "Remove" and the badge shows 1
    inventory_page.add_to_cart(BACKPACK)
    expect(inventory_page.item_button(BACKPACK)).to_have_text("Remove")
    expect(inventory_page.cart_badge).to_have_text("1")

    # Remove: the button goes back to "Add to cart" and the badge disappears
    inventory_page.remove_from_cart(BACKPACK)
    expect(inventory_page.item_button(BACKPACK)).to_have_text("Add to cart")
    expect(inventory_page.cart_badge).to_be_hidden()

    # The cart is empty
    inventory_page.open_cart()
    expect(CartPage(inventory_page.page).items).to_have_count(0)


def test_remove_one_of_several_from_products_page(inventory_page: InventoryPage):
    inventory_page.add_to_cart(BACKPACK)
    inventory_page.add_to_cart(BIKE_LIGHT)
    inventory_page.add_to_cart(BOLT_T_SHIRT)
    expect(inventory_page.cart_badge).to_have_text("3")

    inventory_page.remove_from_cart(BIKE_LIGHT)

    expect(inventory_page.cart_badge).to_have_text("2")
    inventory_page.open_cart()
    expect(CartPage(inventory_page.page).item_names).to_have_text([BACKPACK, BOLT_T_SHIRT])
