# SauceDemo Automation

End-to-end UI test automation for the [SauceDemo](https://www.saucedemo.com) demo store, built with **Python**, **Playwright** and **pytest**.

The suite currently covers the login page: one positive scenario and six negative scenarios, each verifying the exact error message shown to the user.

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
│   ├── login_page.py       # LoginPage: locators and actions for the login page
│   └── inventory_page.py   # InventoryPage: locators for the products page
├── tests/
│   └── test_login.py       # Login test scenarios
├── pytest.ini              # pytest configuration (base URL, test path)
├── requirements.txt        # Python dependencies
└── README.md
```

## Test scenarios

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
