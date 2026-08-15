from playwright.sync_api import Page ,expect
import config
import pytest
from pages.homepage import HomePage
from pages.login import Login

@pytest.mark.smoke
def test_login_flow(page):
    page.goto(config.BASE_URL)
    home = HomePage(page)
    home.login_check()
    login = Login(page)
    login.login(email="surajagrahari077@gmail.com",password="Suraj@1298")
    # home.login_logout_check()



    







































