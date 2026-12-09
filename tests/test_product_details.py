import pytest
from playwright.sync_api import expect

from pages.cart_page import CartPage
from pages.inventory_page import InventoryPage
from pages.product_page import ProductPage

ALL_PRODUCTS = [
    "Sauce Labs Backpack",
    "Sauce Labs Bike Light",
    "Sauce Labs Bolt T-Shirt",
    "Sauce Labs Fleece Jacket",
    "Sauce Labs Onesie",
    "Test.allTheThings() T-Shirt (Red)",
]
BACKPACK = "Sauce Labs Backpack"


@pytest.mark.parametrize("product", ALL_PRODUCTS)
def test_product_page_matches_list(inventory_page: InventoryPage, product):
    # Remember what the products list shows for this product
    expected_price = inventory_page.get_item_price(product)
    expected_description = inventory_page.get_item_description(product)
    expected_image_src = inventory_page.get_item_image_src(product)

    inventory_page.open_product(product)

    product_page = ProductPage(inventory_page.page)
    expect(product_page.page).to_have_url(ProductPage.URL_PATTERN)
    expect(product_page.name).to_have_text(product)
    expect(product_page.description).to_have_text(expected_description)
    expect(product_page.image).to_have_attribute("src", expected_image_src)
    assert product_page.get_price() == expected_price


def test_add_to_cart_from_product_page(inventory_page: InventoryPage):
    inventory_page.open_product(BACKPACK)
    product_page = ProductPage(inventory_page.page)

    product_page.add_to_cart()

    expect(product_page.remove_button).to_be_visible()
    expect(product_page.cart_badge).to_have_text("1")
    product_page.open_cart()
    expect(CartPage(product_page.page).item_names).to_have_text([BACKPACK])


def test_back_to_products_returns_to_list(inventory_page: InventoryPage):
    inventory_page.open_product(BACKPACK)
    product_page = ProductPage(inventory_page.page)

    product_page.back_to_products()

    expect(inventory_page.page).to_have_url(InventoryPage.URL)
    expect(inventory_page.items).to_have_count(len(ALL_PRODUCTS))


def test_product_page_keeps_details_after_refresh(inventory_page: InventoryPage):
    inventory_page.open_product(BACKPACK)
    product_page = ProductPage(inventory_page.page)
    expect(product_page.name).to_have_text(BACKPACK)
    url_before = product_page.page.url
    description_before = product_page.description.inner_text()
    price_before = product_page.get_price()
    image_src_before = product_page.image.get_attribute("src")

    product_page.page.reload()

    expect(product_page.page).to_have_url(url_before)
    expect(product_page.name).to_have_text(BACKPACK)
    expect(product_page.description).to_have_text(description_before)
    expect(product_page.image).to_have_attribute("src", image_src_before)
    assert product_page.get_price() == price_before
