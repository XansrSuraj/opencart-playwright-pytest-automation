from pages.dashboard import Dashboard
import pytest


from pages.cartpage import CartPage

@pytest.mark.smoke
def test_checkout_item(logged_in_page):
    dash = Dashboard(logged_in_page)
    dash.first_item_click()
    chek=CartPage(logged_in_page)
    chek.checkout_item(firstname="sourabh",
        lastname="shinde",
        company_name="SDET",
        add1="Mumbai",
        add2="Noida",
        city_name="Gurugram",
        postal_code="2294001"
    )






































