import pytest
from playwright.sync_api import expect

from pages.inventory_page import InventoryPage

NAME_A_TO_Z = "Name (A to Z)"
NAME_Z_TO_A = "Name (Z to A)"
PRICE_LOW_TO_HIGH = "Price (low to high)"
PRICE_HIGH_TO_LOW = "Price (high to low)"

ALL_SORT_OPTIONS = [NAME_A_TO_Z, NAME_Z_TO_A, PRICE_LOW_TO_HIGH, PRICE_HIGH_TO_LOW]

# Before testing an option, the list is first sorted by its opposite.
# Without this, "Name (A to Z)" would pass even if sorting were broken,
# because the list is already in that order by default.
OPPOSITE_OPTION = {
    NAME_A_TO_Z: NAME_Z_TO_A,
    NAME_Z_TO_A: NAME_A_TO_Z,
    PRICE_LOW_TO_HIGH: PRICE_HIGH_TO_LOW,
    PRICE_HIGH_TO_LOW: PRICE_LOW_TO_HIGH,
}


def check_sorted_by(inventory_page: InventoryPage, option: str, all_products: list):
    """Helper: verify the displayed list is sorted according to `option`.

    For price sorting only the prices are compared, so products with the same price
    (two products cost $15.99) may appear in either order.
    """
    names = inventory_page.get_item_names()
    prices = inventory_page.get_item_prices()

    if option == NAME_A_TO_Z:
        assert names == sorted(names)
    elif option == NAME_Z_TO_A:
        assert names == sorted(names, reverse=True)
    elif option == PRICE_LOW_TO_HIGH:
        assert prices == sorted(prices)
    elif option == PRICE_HIGH_TO_LOW:
        assert prices == sorted(prices, reverse=True)

    # Sorting only changes the order: no product is added or lost
    assert sorted(names) == sorted(all_products)


def test_sort_menu_has_all_options(inventory_page: InventoryPage):
    expect(inventory_page.sort_options).to_have_text(ALL_SORT_OPTIONS)


def test_default_sort_is_name_a_to_z(inventory_page: InventoryPage):
    expect(inventory_page.active_sort_option).to_have_text(NAME_A_TO_Z)
    names = inventory_page.get_item_names()
    assert names == sorted(names)


@pytest.mark.parametrize("option", ALL_SORT_OPTIONS)
def test_sort_orders_products_correctly(inventory_page: InventoryPage, option):
    all_products = inventory_page.get_item_names()
    inventory_page.sort_by(OPPOSITE_OPTION[option])

    inventory_page.sort_by(option)

    check_sorted_by(inventory_page, option, all_products)


@pytest.mark.parametrize("option", ALL_SORT_OPTIONS)
def test_selected_option_is_shown_after_sorting(inventory_page: InventoryPage, option):
    inventory_page.sort_by(OPPOSITE_OPTION[option])

    inventory_page.sort_by(option)

    expect(inventory_page.active_sort_option).to_have_text(option)


def test_sort_then_sort_again_updates_list(inventory_page: InventoryPage):
    all_products = inventory_page.get_item_names()

    inventory_page.sort_by(PRICE_LOW_TO_HIGH)
    check_sorted_by(inventory_page, PRICE_LOW_TO_HIGH, all_products)
    order_after_first_sort = inventory_page.get_item_names()

    inventory_page.sort_by(NAME_Z_TO_A)
    check_sorted_by(inventory_page, NAME_Z_TO_A, all_products)
    expect(inventory_page.active_sort_option).to_have_text(NAME_Z_TO_A)
    assert inventory_page.get_item_names() != order_after_first_sort
