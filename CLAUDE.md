# CLAUDE.md

## Working with me

- Always reply to me in Hebrew, in simple language (I'm a manual QA learning automation).
- Code, code comments, README and commit messages: always in English.
- Never change a test just to make it pass. If the site behaves unexpectedly, stop and tell me.
- Don't push to GitHub. I push myself via GitHub Desktop.

## Project

UI test automation for https://www.saucedemo.com with Python, Playwright and pytest, using the Page Object Model.

- `pages/`: page objects (locators and actions)
- `tests/`: test files; `tests/conftest.py` holds the `--user` option and the `inventory_page` login fixture

Run the tests from the project folder:

```bash
.venv/bin/pytest -v
.venv/bin/pytest -v --headed --slowmo 500
.venv/bin/pytest -v --user problem_user
```
