from typing import List

from playwright.sync_api import Page

from pages.base_page import BasePage, parse_price


class CheckoutPage(BasePage):
    """SauceDemo checkout process. It has three steps, each on its own URL:
    1. Your Information  - first name, last name, postal code
    2. Overview          - items, item total, tax and total
    3. Complete          - the "Thank you for your order!" message
    """

    STEP_ONE_URL = "https://www.saucedemo.com/checkout-step-one.html"
    STEP_TWO_URL = "https://www.saucedemo.com/checkout-step-two.html"
    COMPLETE_URL = "https://www.saucedemo.com/checkout-complete.html"

    def __init__(self, page: Page):
        super().__init__(page)
        # Step 1: Your Information
        self.first_name_input = page.locator("[data-test='firstName']")
        self.last_name_input = page.locator("[data-test='lastName']")
        self.postal_code_input = page.locator("[data-test='postalCode']")
        self.continue_button = page.locator("[data-test='continue']")
        self.error_message = page.locator("[data-test='error']")

        # Step 2: Overview
        self.item_prices = page.locator("[data-test='inventory-item-price']")
        self.subtotal_label = page.locator("[data-test='subtotal-label']")
        self.tax_label = page.locator("[data-test='tax-label']")
        self.total_label = page.locator("[data-test='total-label']")
        self.finish_button = page.locator("[data-test='finish']")

        # Steps 1 and 2 both have a Cancel button
        self.cancel_button = page.locator("[data-test='cancel']")

        # Step 3: Complete
        self.complete_header = page.locator("[data-test='complete-header']")

    # ----- Step 1 -----

    def fill_information(self, first_name: str, last_name: str, postal_code: str):
        """Fill in the 'Your Information' form and click Continue."""
        self.first_name_input.fill(first_name)
        self.last_name_input.fill(last_name)
        self.postal_code_input.fill(postal_code)
        self.continue_button.click()

    # ----- Step 2 -----

    def get_item_prices(self) -> List[float]:
        """The price of every item listed in the overview."""
        return [parse_price(text) for text in self.item_prices.all_inner_texts()]

    def get_subtotal(self) -> float:
        """The 'Item total' amount."""
        return parse_price(self.subtotal_label.inner_text())

    def get_tax(self) -> float:
        """The 'Tax' amount."""
        return parse_price(self.tax_label.inner_text())

    def get_total(self) -> float:
        """The 'Total' amount."""
        return parse_price(self.total_label.inner_text())

    def finish(self):
        """Click 'Finish' to place the order."""
        self.finish_button.click()

    # ----- Steps 1 and 2 -----

    def cancel(self):
        """Click 'Cancel'."""
        self.cancel_button.click()
