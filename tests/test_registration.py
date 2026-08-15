from playwright.sync_api import Page,expect
import config
import pytest
from pages.homepage import HomePage
from pages.registration import Registration

@pytest.mark.smoke
def test_register_user(page):
  
    page.goto(config.BASE_URL)
   
    home = HomePage(page)
    home.registeration()
    regist = Registration(page)
    regist.registration_fill( firstname= "sourabh",
        lastname= "Shinde",
        pwd= "Suraj@1298",
        pwdc="Suraj@1298")

@pytest.mark.smoke 
def test_registration_logout_check(page):
    page.goto(config.BASE_URL)
    home = HomePage(page)
    home.registeration()
    

    regist = Registration(page)
    regist.registration_fill(firstname="Sourabh",lastname="shinde",pwd="Suraj@1298",pwdc="Suraj@1298")
    home.registration_logout()

    






































































