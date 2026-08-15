from playwright.sync_api import Page , expect

class HomePage:
    def __init__(self,page:Page):
        self.page = page
        self.myaccount = self.page.locator("//span[text() = 'My Account']")
        self.register = self.page.locator("a[href$='https://opencart.abstracta.us:443/index.php?route=account/register']")
        self.login = self.page.locator("a[href$='https://opencart.abstracta.us:443/index.php?route=account/login']")
        self.wishlist = self.page.locator("//a[@id='wishlist-total'][@title='Wish List (3)']")
        self.shoppingcart = self.page.locator("//span[contains(text(),'Shopping Cart')]")
        self.checkout = self.page.locator("//span[contains(text(),'Checkout')]")
        self.logoutchk = self.page.locator("ul>li>[href$='https://opencart.abstracta.us:443/index.php?route=account/logout']")
        self.logout_visible = self.page.get_by_text("Logout")
        self.login_logout = self.page.locator("//a[contains(text(), 'Logout')]")




    
    def check_logout_visible(self):
        self.myaccount.click()

    def login_logout_check(self):
        self.myaccount.click()
        self.login_logout.click()
        


    def registeration(self):
        self.myaccount.click()
        self.register.click()

    def registration_logout(self):
        self.myaccount.click()
        self.logoutchk.click()

    def login_check(self):
        self.myaccount.click()
        self.login.click()

    






































