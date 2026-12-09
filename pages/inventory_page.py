from typing import List

from playwright.sync_api import Locator, Page

from pages.base_page import BasePage, parse_price


class InventoryPage(BasePage):
    """SauceDemo products page: the page shown after a successful login."""

    URL = "https://www.saucedemo.com/inventory.html"

    def __init__(self, page: Page):
        super().__init__(page)
        # Page elements (locators)
        self.title = page.locator("[data-test='title']")
        self.items = page.locator("[data-test='inventory-item']")
        self.item_names = page.locator("[data-test='inventory-item-name']")
        self.item_prices = page.locator("[data-test='inventory-item-price']")
        self.item_images = self.items.locator("img")

        # Sort menu: the <select> element, its options, and the text showing the selected option
        self.sort_dropdown = page.locator("[data-test='product-sort-container']")
        self.sort_options = self.sort_dropdown.locator("option")
        self.active_sort_option = page.locator("[data-test='active-option']")

    # ----- Product cards -----

    def item(self, name: str) -> Locator:
        """The product card whose name is exactly `name`."""
        return self.items.filter(
            has=self.page.locator("[data-test='inventory-item-name']").get_by_text(name, exact=True)
        )

    def item_button(self, name: str) -> Locator:
        """The 'Add to cart' / 'Remove' button on the given product's card."""
        return self.item(name).locator("button")

    def add_to_cart(self, name: str):
        """Click 'Add to cart' on the given product."""
        self.item(name).get_by_role("button", name="Add to cart").click()

    def remove_from_cart(self, name: str):
        """Click 'Remove' on the given product."""
        self.item(name).get_by_role("button", name="Remove").click()

    def open_product(self, name: str):
        """Click the product's name to open its details page."""
        self.item(name).locator("[data-test='inventory-item-name']").click()

    def get_item_price(self, name: str) -> float:
        """The price shown on the given product's card."""
        return parse_price(self.item(name).locator("[data-test='inventory-item-price']").inner_text())

    def get_item_description(self, name: str) -> str:
        """The description shown on the given product's card."""
        return self.item(name).locator("[data-test='inventory-item-desc']").inner_text()

    def get_item_image_src(self, name: str) -> str:
        """The image address (src) on the given product's card."""
        return self.item(name).locator("img").get_attribute("src")

    # ----- The whole list -----

    def get_item_names(self) -> List[str]:
        """All product names, in the order they are displayed."""
        return self.item_names.all_inner_texts()

    def get_item_prices(self) -> List[float]:
        """All product prices, in the order they are displayed."""
        return [parse_price(text) for text in self.item_prices.all_inner_texts()]

    def get_image_srcs(self) -> List[str]:
        """The image address (src) of every product, in the order they are displayed."""
        return [image.get_attribute("src") for image in self.item_images.all()]

    # ----- Sorting -----

    def sort_by(self, option: str):
        """Choose a sort option by its visible text, e.g. 'Price (low to high)'."""
        self.sort_dropdown.select_option(label=option)
