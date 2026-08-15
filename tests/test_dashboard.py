from playwright.sync_api import Page, expect
import config
import pytest
from pages.dashboard import Dashboard



@pytest.mark.smoke
def test_add_cart(logged_in_page):
    dash = Dashboard(logged_in_page)
    dash.first_item_click()
    expect(logged_in_page).to_have_url("http://opencart.abstracta.us/index.php?route=checkout/cart")



    























