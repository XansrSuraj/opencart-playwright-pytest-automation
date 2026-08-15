from playwright.sync_api import Page, expect


class Dashboard:
    def __init__(self,page:Page):
        self.page = page
        self.first_item = self.page.locator("//div[@id='content']//div[1]//div[1]//div[3]//button[1]//i[1]")
        self.add_to_cart_success = self.page.locator(".alert-success")
        self.cart_click = self.page.locator("//button[contains(@class,'btn btn-inverse btn-block btn-lg dropdown-toggle')]")
        self.view_cart = self.page.get_by_text("View Cart")





    def first_item_click(self):
        self.first_item.click()

        expect(self.add_to_cart_success).to_be_visible()
        self.cart_click.click()
        self.view_cart.click()
        
        

        


























