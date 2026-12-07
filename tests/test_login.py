from playwright.sync_api import Page, expect


def test_login_with_standard_user(page: Page):
    # 1. פתיחת דף הכניסה
    page.goto("/")

    # 2. מילוי שם משתמש וסיסמה
    page.locator("#user-name").fill("standard_user")
    page.locator("#password").fill("secret_sauce")

    # 3. לחיצה על כפתור Login
    page.locator("#login-button").click()

    # 4. בדיקות: הגענו לדף המוצרים
    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")
    expect(page.locator(".title")).to_have_text("Products")


# ---------- בדיקות שליליות: התחברות שאמורה להיכשל ----------

# הודעות השגיאה שהאתר מציג
WRONG_CREDENTIALS_ERROR = "Epic sadface: Username and password do not match any user in this service"
USERNAME_REQUIRED_ERROR = "Epic sadface: Username is required"
PASSWORD_REQUIRED_ERROR = "Epic sadface: Password is required"
LOCKED_OUT_ERROR = "Epic sadface: Sorry, this user has been locked out."


def login(page: Page, username: str, password: str):
    """פונקציית עזר: פותחת את דף הכניסה, ממלאת פרטים ולוחצת Login"""
    page.goto("/")
    page.locator("#user-name").fill(username)
    page.locator("#password").fill(password)
    page.locator("#login-button").click()


def check_login_error(page: Page, expected_message: str):
    """פונקציית עזר: בודקת שמופיעה הודעת השגיאה הנכונה ושנשארנו בדף הכניסה"""
    expect(page.locator("[data-test='error']")).to_have_text(expected_message)
    expect(page).to_have_url("https://www.saucedemo.com/")


def test_login_with_wrong_password(page: Page):
    login(page, "standard_user", "wrong_password")
    check_login_error(page, WRONG_CREDENTIALS_ERROR)


def test_login_with_non_existing_user(page: Page):
    login(page, "no_such_user", "secret_sauce")
    check_login_error(page, WRONG_CREDENTIALS_ERROR)


def test_login_with_empty_username(page: Page):
    login(page, "", "secret_sauce")
    check_login_error(page, USERNAME_REQUIRED_ERROR)


def test_login_with_empty_password(page: Page):
    login(page, "standard_user", "")
    check_login_error(page, PASSWORD_REQUIRED_ERROR)


def test_login_with_locked_out_user(page: Page):
    login(page, "locked_out_user", "secret_sauce")
    check_login_error(page, LOCKED_OUT_ERROR)


def test_login_with_special_characters(page: Page):
    login(page, "!@#$%^&*()<>'\"", "!@#$%^&*()<>'\"")
    check_login_error(page, WRONG_CREDENTIALS_ERROR)
