from playwright.sync_api import expect

from pages.inventory_page import InventoryPage

# Sauce Labs pages on social media.
# Only the links' addresses are checked: the tests do not open the external sites.
TWITTER_URL = "https://x.com/saucelabs"  # Twitter is now called X
FACEBOOK_URL = "https://www.facebook.com/saucelabs"
LINKEDIN_URL = "https://www.linkedin.com/company/sauce-labs/"


def test_twitter_link_points_to_sauce_labs(inventory_page: InventoryPage):
    expect(inventory_page.twitter_link).to_be_visible()
    expect(inventory_page.twitter_link).to_have_attribute("href", TWITTER_URL)


def test_facebook_link_points_to_sauce_labs(inventory_page: InventoryPage):
    expect(inventory_page.facebook_link).to_be_visible()
    expect(inventory_page.facebook_link).to_have_attribute("href", FACEBOOK_URL)


def test_linkedin_link_points_to_sauce_labs(inventory_page: InventoryPage):
    expect(inventory_page.linkedin_link).to_be_visible()
    expect(inventory_page.linkedin_link).to_have_attribute("href", LINKEDIN_URL)
