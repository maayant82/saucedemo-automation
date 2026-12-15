# SauceDemo Automation

[![Tests](https://github.com/maayant82/saucedemo-automation/actions/workflows/tests.yml/badge.svg?branch=main)](https://github.com/maayant82/saucedemo-automation/actions/workflows/tests.yml)

End-to-end UI test automation for the [SauceDemo](https://www.saucedemo.com) demo store, built with **Python**, **Playwright** and **pytest**, using the **Page Object Model** pattern.

The suite covers login, the products list, sorting, product details pages, the shopping cart, the checkout process, the side menu and the social media links (52 tests), and documents three findings in the site's behavior.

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
│   ├── base_page.py        # BasePage: shared by all pages (cart icon and badge, side menu, social media links)
│   ├── login_page.py       # LoginPage: login form
│   ├── inventory_page.py   # InventoryPage: product list, sort menu, add to / remove from cart, images
│   ├── product_page.py     # ProductPage: single product details, add to cart, back to products
│   ├── cart_page.py        # CartPage: cart items, remove, checkout
│   └── checkout_page.py    # CheckoutPage: information form, overview, completion
├── tests/
│   ├── conftest.py              # --user option and `inventory_page` fixture (logged in as the selected user)
│   ├── test_login.py            # Login scenarios
│   ├── test_inventory.py        # Products list scenarios (images, add/remove)
│   ├── test_sorting.py          # Sorting scenarios
│   ├── test_product_details.py  # Product details page scenarios
│   ├── test_cart.py             # Shopping cart scenarios
│   ├── test_checkout.py         # Checkout scenarios
│   ├── test_side_menu.py        # Side menu scenarios (About, Logout, Reset App State)
│   └── test_social_links.py     # Social media links in the footer
├── pytest.ini              # pytest configuration (base URL, test path)
├── requirements.txt        # Python dependencies
└── README.md
```

## Test scenarios

| Area | File | Tests |
|------|------|-------|
| Login | `test_login.py` | 7 |
| Products list | `test_inventory.py` | 3 |
| Sorting | `test_sorting.py` | 11 |
| Product details | `test_product_details.py` | 9 |
| Shopping cart | `test_cart.py` | 6 |
| Checkout | `test_checkout.py` | 8 |
| Side menu | `test_side_menu.py` | 5 |
| Social media links | `test_social_links.py` | 3 |
| **Total** | | **52** |

Parametrized tests are counted once per run, e.g. `test_product_page_matches_list` (×6) counts as 6.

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

### Products list (`test_inventory.py`)

| Test | Scenario | Expected result |
|------|----------|-----------------|
| `test_every_product_has_a_different_image` | Compare the image address (`src`) of all 6 products | All 6 addresses are different |
| `test_add_then_remove_from_products_page` | Add a product, then click Remove on the products page | Button changes to Remove and badge shows 1; then back to Add to cart, badge hidden, cart empty |
| `test_remove_one_of_several_from_products_page` | Add three products, remove one on the products page | Badge shows 2; only the removed product leaves the cart |

### Sorting (`test_sorting.py`)

| Test | Scenario | Expected result |
|------|----------|-----------------|
| `test_sort_menu_has_all_options` | Open the sort menu | All 4 options: Name (A to Z), Name (Z to A), Price (low to high), Price (high to low) |
| `test_default_sort_is_name_a_to_z` | Log in without sorting | Name (A to Z) is selected and the list is in that order |
| `test_sort_orders_products_correctly` (×4) | Choose each sort option | Products are in the correct order; no product is added or lost |
| `test_selected_option_is_shown_after_sorting` (×4) | Choose each sort option | The menu shows the selected option |
| `test_sort_then_sort_again_updates_list` | Sort by Price (low to high), then by Name (Z to A) | The list changes and is correct after each sort |

Before each option is tested, the list is first sorted by the opposite option. Otherwise Name (A to Z) would pass even if sorting were broken, because the list starts in that order. For price sorting only the prices are compared, so the two products that cost $15.99 may appear in either order.

### Product details (`test_product_details.py`)

| Test | Scenario | Expected result |
|------|----------|-----------------|
| `test_product_page_matches_list` (×6) | Click each product in the list | Product page shows the same name, price, description and image as the list |
| `test_add_to_cart_from_product_page` | Add to cart from the product page | Button changes to Remove; badge shows 1; the product is in the cart |
| `test_back_to_products_returns_to_list` | Click Back to products | Back on the products list with all 6 products |
| `test_product_page_keeps_details_after_refresh` | Refresh the product page | Same URL, name, price, description and image |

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
| `test_cancel_on_overview_step_returns_to_cart` | Cancel on the overview step | Back to the cart; products still there. See [KI-2](#ki-2-cancel-on-the-checkout-overview-step-goes-to-the-products-page-instead-of-the-cart) |
| `test_checkout_with_empty_cart_is_blocked` | Checkout with an empty cart | Checkout is blocked. See [KI-1](#ki-1-checkout-can-be-completed-with-an-empty-cart) |

### Side menu (`test_side_menu.py`)

| Test | Scenario | Expected result |
|------|----------|-----------------|
| `test_about_link_points_to_sauce_labs` | Open the side menu and check the About link | The link points to `https://saucelabs.com/` (the external site is not opened) |
| `test_logout_returns_to_login_page` | Click Logout | Back on the login page |
| `test_products_page_is_blocked_after_logout` | Log out, then open `inventory.html` directly by URL | Redirected to the login page with "You can only access '/inventory.html' when you are logged in."; no products shown |
| `test_reset_app_state_empties_cart` | Add two products, then click Reset App State | Badge is hidden; the cart is empty |
| `test_reset_app_state_resets_product_buttons` | Add two products, then click Reset App State | Both buttons return to Add to cart. See [KI-3](#ki-3-reset-app-state-leaves-the-product-buttons-on-remove) |

### Social media links (`test_social_links.py`)

| Test | Scenario | Expected result |
|------|----------|-----------------|
| `test_twitter_link_points_to_sauce_labs` | Check the Twitter (X) link in the footer | The link points to `https://x.com/saucelabs` |
| `test_facebook_link_points_to_sauce_labs` | Check the Facebook link in the footer | The link points to `https://www.facebook.com/saucelabs` |
| `test_linkedin_link_points_to_sauce_labs` | Check the LinkedIn link in the footer | The link points to `https://www.linkedin.com/company/sauce-labs/` |

Only the link addresses (`href`) are checked; the external sites are not opened.

## Known Issues

The tests for these issues describe the **expected** behavior and are marked `@pytest.mark.xfail(strict=True)`:

- While the issue exists, the test is reported as `XFAIL` (expected failure) and does not fail the run.
- Once the site is fixed, the test passes unexpectedly, is reported as `XPASS`, and **fails the run** because of `strict=True`. This is a reminder to remove the marker.

To see the actual failures, run:

```bash
pytest -v --runxfail -k "overview_step or empty_cart or resets_product_buttons"
```

### KI-1: Checkout can be completed with an empty cart

| | |
|---|---|
| **Severity** | Medium. Users can place empty $0.00 orders, which is a business-logic gap. No money is charged and no data is lost. |
| **Test** | `test_checkout_with_empty_cart_is_blocked` |

**Steps to reproduce**
1. Log in as `standard_user` / `secret_sauce`.
2. Without adding any products, click the shopping cart icon.
3. Click **Checkout**.
4. Fill in First Name, Last Name and Zip/Postal Code, then click **Continue**.
5. Click **Finish**.

**Expected result**
Checkout is blocked while the cart is empty: the user stays on the cart page (`cart.html`), for example with the Checkout button disabled or a message that the cart is empty.

**Actual result**
The user is taken to the checkout information page (`checkout-step-one.html`). The Overview shows `Item total: $0` and `Total: $0.00`, and clicking **Finish** shows "Thank you for your order!".

### KI-2: Cancel on the checkout Overview step goes to the products page instead of the cart

| | |
|---|---|
| **Severity** | Low. Inconsistent navigation: the items stay in the cart and no data is lost, but the user must navigate back to the cart manually. |
| **Test** | `test_cancel_on_overview_step_returns_to_cart` |

**Steps to reproduce**
1. Log in as `standard_user` / `secret_sauce`.
2. Add "Sauce Labs Backpack" and "Sauce Labs Bike Light" to the cart.
3. Open the cart and click **Checkout**.
4. Fill in First Name, Last Name and Zip/Postal Code, then click **Continue**.
5. On the **Checkout: Overview** page, click **Cancel**.

**Expected result**
The user returns to the cart page (`cart.html`) with both products in it, the same as Cancel on the information step.

**Actual result**
The user is taken to the products page (`inventory.html`). Both products are still in the cart (badge shows 2).

### KI-3: Reset App State leaves the product buttons on "Remove"

| | |
|---|---|
| **Severity** | Low. The cart is emptied correctly, but the products page shows a wrong state: products that are no longer in the cart still show "Remove". |
| **Test** | `test_reset_app_state_resets_product_buttons` |

**Steps to reproduce**
1. Log in as `standard_user` / `secret_sauce`.
2. Add "Sauce Labs Backpack" and "Sauce Labs Bike Light" to the cart.
3. Open the side menu (☰) and click **Reset App State**.

**Expected result**
The cart is empty, the badge is hidden, and the buttons of both products return to **Add to cart**.

**Actual result**
The cart is empty and the badge is hidden, but both products still show **Remove**.

## Exploratory Testing: problem_user

SauceDemo includes `problem_user`, an account with intentionally broken behavior. This exercise compared manual exploratory testing with the existing automated suite for that user.

### 1. Manual exploratory testing

Exploring the site manually as `problem_user` found **7 bugs**:

| # | Bug | Caught by automation? |
|---|-----|-----------------------|
| 1 | All product images show the same dog picture instead of the real product | ✅ Yes |
| 2 | 3 products can't be added to the cart: Sauce Labs Bolt T-Shirt, Test.allTheThings() T-Shirt (Red), Sauce Labs Fleece Jacket | ✅ Yes |
| 3 | Remove doesn't work from the products page | ✅ Yes |
| 4 | The Last Name field can't be filled in checkout, so an order can't be completed | ✅ Yes |
| 5 | Sauce Labs Fleece Jacket opens an "Item not found" page | ✅ Yes |
| 6 | Clicking a product opens a different product's page | ✅ Yes |
| 7 | Sorting doesn't work: the order never changes | ✅ Yes |

### 2. Running the existing automation as problem_user

> **Note:** the results below are for the version of the suite with 44 tests, before the side menu tests were added.

```bash
pytest -v --user problem_user
```

Result: **25 failed, 18 passed, 1 xfailed**. The automation now catches **all 7 bugs**.

The first run, before the tests for the uncovered areas were added, gave 7 failed, 13 passed, 1 xfailed and caught only 2 of the 7 bugs (#2 and #4).

### 3. What I learned

- **Automation only catches what it explicitly checks.** The first suite had no tests for images, sorting, product details pages or removing from the products page, so those bugs went unnoticed.
- **Several failures can share one root cause.** Most of the checkout failures came from the single Last Name bug.
- **A test can pass for the wrong reason.** "Missing last name" passed only because the field can't be filled, and the `xfail` test showed `XPASS` without the bug being fixed.
- **One bug can hide another.** A test stops at its first failed assertion. `test_remove_one_of_several_from_products_page` fails while adding the Bolt T-Shirt (#2), so it never gets to check Remove (#3).
- **A test can pass because the starting state is already correct.** Sorting by Name (A to Z) passes even though sorting is broken: the list starts in that order, and sorting by the opposite option first does not help when sorting never changes anything.

### 4. Next step

Done: tests were added for sorting, the product details page, product images and removing items from the products page, and the gaps are closed. All 7 bugs are now caught.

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

### Running with a different user

The cart and checkout tests log in as `standard_user` by default. Use `--user` to run them as another SauceDemo user:

```bash
pytest -v --user problem_user
```

Available users: `standard_user`, `problem_user`, `performance_glitch_user`, `error_user`, `visual_user` (all with the password `secret_sauce`). The selected user is shown at the top of the run as `saucedemo user: ...`.

The login tests in `test_login.py` always use their own fixed users (for example `locked_out_user`), so `--user` does not affect them. CI runs without `--user`, so it always uses `standard_user`.

## Continuous Integration

The tests run automatically with [GitHub Actions](https://github.com/maayant82/saucedemo-automation/actions/workflows/tests.yml) on every push to `main` and on every pull request to `main`. You can also start a run manually from the **Actions** tab: **Tests → Run workflow**.

The workflow is defined in [`.github/workflows/tests.yml`](.github/workflows/tests.yml). When a test fails, a Playwright trace of it is uploaded as the `playwright-traces` artifact of the run. Open it with `playwright show-trace <file>.zip` or at [trace.playwright.dev](https://trace.playwright.dev).

## Notes

- Tests follow the **Page Object Model**: locators and page actions live in `pages/`, while tests in `tests/` contain only the scenario steps and assertions.
- Elements are located by `id` and `data-test` attributes, which are the most stable selectors on this site.
- The credentials used are the public demo accounts published on the SauceDemo login page.
