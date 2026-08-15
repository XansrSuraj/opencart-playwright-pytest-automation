from playwright.sync_api import Page,expect

class Login:
    def __init__(self,page:Page):
        self.page = page
        self.input_email = self.page.locator("//input[@id='input-email']")
        self.input_pass = self.page.locator("//input[@id='input-password']")
        self.submit_btn = self.page.locator("//input[@type='submit']")
        

        
        


    def login(self,email,password):
        self.input_email.fill(email)
        self.input_pass.fill(password)
        self.submit_btn.click()
        
    

































