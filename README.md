# SauceDemo Automation

End-to-end UI test automation for the [SauceDemo](https://www.saucedemo.com) demo store, built with **Python**, **Playwright** and **pytest**, using the **Page Object Model** pattern.

The suite covers login, the shopping cart and the checkout process (21 tests), and documents two findings in the site's behavior.

## Tech stack

| Tool | Purpose |
|------|---------|
| [Python 3.9+](https://www.python.org/) | Programming language |
| [Playwright](https://playwright.dev/python/) | Browser automation |
| [pytest](https://docs.pytest.org/) | Test runner and assertions |
| [pytest-playwright](https://pypi.org/project/pytest-playwright/) | pytest plugin that provides the `page` fixture and browser options |

## Project structure

```
saucedemo-automation/
├── pages/                  # Page Object Model classes
│   ├── base_page.py        # BasePage: header shared by all pages (cart icon and badge)
│   ├── login_page.py       # LoginPage: login form
│   ├── inventory_page.py   # InventoryPage: product list, add to cart
│   ├── cart_page.py        # CartPage: cart items, remove, checkout
│   └── checkout_page.py    # CheckoutPage: information form, overview, completion
├── tests/
│   ├── conftest.py         # Shared fixture: `inventory_page` (logged in as standard_user)
│   ├── test_login.py       # Login scenarios
│   ├── test_cart.py        # Shopping cart scenarios
│   └── test_checkout.py    # Checkout scenarios
├── pytest.ini              # pytest configuration (base URL, test path)
├── requirements.txt        # Python dependencies
└── README.md
```

## Test scenarios

### Login (`test_login.py`)

| Test | Scenario | Expected result |
|------|----------|-----------------|
| `test_login_with_standard_user` | Valid user `standard_user` / `secret_sauce` | Redirected to the Products page |
| `test_login_with_wrong_password` | Valid user, wrong password | "Username and password do not match any user in this service" |
| `test_login_with_non_existing_user` | Unknown username | "Username and password do not match any user in this service" |
| `test_login_with_empty_username` | Username field left empty | "Username is required" |
| `test_login_with_empty_password` | Password field left empty | "Password is required" |
| `test_login_with_locked_out_user` | User `locked_out_user` | "Sorry, this user has been locked out." |
| `test_login_with_special_characters` | Special characters in both fields | "Username and password do not match any user in this service" |

Every negative test also verifies that the user stays on the login page.

### Shopping cart (`test_cart.py`)

| Test | Scenario | Expected result |
|------|----------|-----------------|
| `test_add_single_item_to_cart` | Add one product | Badge shows 1; cart shows the product with the same name and price |
| `test_add_multiple_items_to_cart` | Add three products | Badge shows 3; all three are in the cart |
| `test_remove_one_of_several_items` | Remove one of three products from the cart | It disappears; badge shows 2 |
| `test_remove_last_item_empties_cart` | Remove the only product | Cart is empty; badge is hidden |
| `test_cart_keeps_items_after_page_refresh` | Refresh the cart page | Products are still there |
| `test_cart_keeps_items_after_navigating_away_and_back` | Go to the products page and back | Products are still there |

### Checkout (`test_checkout.py`)

| Test | Scenario | Expected result |
|------|----------|-----------------|
| `test_complete_purchase` | Full purchase flow | "Thank you for your order!"; cart is emptied |
| `test_checkout_required_fields` (×3) | First name / last name / postal code missing | Matching "... is required" error for each field |
| `test_checkout_price_calculation` | Three products | Item total = sum of prices; Total = item total + tax |
| `test_cancel_on_information_step_returns_to_cart` | Cancel on the information step | Back to the cart; products still there |
| `test_cancel_on_overview_step_returns_to_cart` | Cancel on the overview step | **Known finding** (see below) |
| `test_checkout_with_empty_cart_is_blocked` | Checkout with an empty cart | **Known finding** (see below) |

## Findings

These tests describe the expected behavior and are marked `xfail(strict=True)`: they are reported as `XFAIL` while the issue exists, and will fail as `XPASS` once the site is fixed, as a reminder to remove the marker.

1. **Checkout is allowed with an empty cart.** The user can complete every step and receives "Thank you for your order!" for an order totaling $0.00.
2. **Cancel on the Overview step goes to the products page, not the cart.** Cancel on the information step does return to the cart. The items stay in the cart in both cases.

## Getting started

### Prerequisites

- Python 3.9 or later
- Git

### Installation

```bash
git clone https://github.com/maayant82/saucedemo-automation.git
cd saucedemo-automation

python3 -m venv .venv
source .venv/bin/activate        # On Windows: .venv\Scripts\activate

pip install -r requirements.txt
playwright install chromium
```

## Running the tests

Run all tests (headless):

```bash
pytest -v
```

Watch the tests run in a visible browser, slowed down:

```bash
pytest -v --headed --slowmo 500
```

Run a single test by name:

```bash
pytest -v -k locked_out
```

Run in a different browser:

```bash
playwright install firefox
pytest -v --browser firefox
```

## Notes

- Tests follow the **Page Object Model**: locators and page actions live in `pages/`, while tests in `tests/` contain only the scenario steps and assertions.
- Elements are located by `id` and `data-test` attributes, which are the most stable selectors on this site.
- The credentials used are the public demo accounts published on the SauceDemo login page.
