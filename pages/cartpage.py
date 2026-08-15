from playwright.sync_api import Page, expect


class CartPage:
    def __init__(self, page: Page):
        self.page = page

        self.checkout_click = page.get_by_role(
            "link",
            name="Checkout",
            exact=True
        )

        self.new_address = page.get_by_label(
            "I want to use a new address"
        )

        self.fname = page.locator("#input-payment-firstname")
        self.lname = page.locator("#input-payment-lastname")
        self.company = page.locator("#input-payment-company")
        self.address_1 = page.locator("#input-payment-address-1")
        self.address_2 = page.locator("#input-payment-address-2")
        self.city = page.locator("#input-payment-city")
        self.post_code = page.locator("#input-payment-postcode")
        self.country = page.locator("#input-payment-country")
        self.state = page.locator("#input-payment-zone")

        self.continue_btn = page.locator("#button-payment-address")
        self.text_area = self.page.locator("[name='comment']")
        self.checkbox = self.page.get_by_role("checkbox")
        self.cont_btn = self.page.locator("#button-payment-method")
        self.confirm_btn = self.page.locator("#button-confirm")
        self.continue_page = self.page.get_by_role("link", name="Continue")

    def checkout_item(
        self,
        firstname,
        lastname,
        company_name,
        add1,
        add2,
        city_name,
        postal_code
    ):
        self.checkout_click.click()

        self.new_address.check()

        self.fname.fill(firstname)
        self.lname.fill(lastname)
        self.company.fill(company_name)
        self.address_1.fill(add1)
        self.address_2.fill(add2)
        self.city.fill(city_name)
        self.post_code.fill(postal_code)

        self.country.select_option(label="United States")
        self.state.select_option(label="New York")

        self.continue_btn.click()
        self.text_area.fill("ok ok ok ok ok ok ok ok")
        self.checkbox.click()
        self.cont_btn.click()
        self.confirm_btn.click()
        self.continue_page.click()
        

