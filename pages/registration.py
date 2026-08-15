from playwright.sync_api import Page, expect
import time
import random


class Registration:

    def __init__(self, page: Page):
        self.page = page
        self.account = self.page.locator("//h1[contains(text(),'Account')]")
        self.fname = self.page.locator("//input[@name='firstname']")
        self.lname = self.page.locator("//input[@name='lastname']")
        self.email = self.page.locator("//input[@name='email']")
        self.telephone = self.page.locator("//input[@name='telephone']")
        self.password = self.page.locator("//input[@name='password']")
        self.confirmpass = self.page.locator("//input[@name='confirm']")
        self.privacyagree = self.page.locator("//input[@name='agree']")
        self.continuebtn = self.page.locator("//input[@value='Continue']")
        self.congrats = self.page.get_by_text("Congratulations! Your new account has been successfully created!", exact=True)
        self.congratscont = self.page.locator("//a[contains(text(),'Continue')]")




    def registration_fill(self, firstname, lastname,pwd,pwdc):
        self.fname.fill(firstname)
        self.lname.fill(lastname)
        self.email.fill(f"test{int(time.time())}@test.com")
        phone_number = str(random.randint(6000000000, 9999999999))
        self.telephone.fill(phone_number)
        # Hard assertion
        self.password.fill(pwd)
        self.confirmpass.fill(pwdc)
        self.privacyagree.check()
        self.continuebtn.click()
        expect(self.congrats).to_be_visible()
        self.congratscont.click()
        


    def registration_logout_check(self,firstname,lastname,pwd,pwdc):
        self.fname.fill(firstname)
        self.lname.fill(lastname)
        self.email.fill(f"test{int(time.time())}@test.com")
        phone_number = str(random.randint(6000000000, 9999999999))
        self.telephone.fill(phone_number)
        self.password.fill(pwd)
        self.confirmpass.fill(pwdc)
        self.privacyagree.check()
        self.continuebtn.click()
        expect(self.congrats).to_be_visible()
        self.congratscont.click()
        
















































        