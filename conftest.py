import os
import pytest
import allure

from pytest_html import extras

import config
from pages.homepage import HomePage
from pages.login import Login


@pytest.fixture
def logged_in_page(page):
    page.goto(config.BASE_URL)

    home = HomePage(page)
    home.login_check()

    login = Login(page)
    login.login(
        email=config.EMAIL,
        password=config.PASSWORD
    )

    page.goto(config.BASE_URL)

    return page


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:

        page = (
            item.funcargs.get("page")
            or item.funcargs.get("logged_in_page")
        )

        if page:
            os.makedirs(
                "reports/screenshots",
                exist_ok=True
            )

            screenshot_path = (
                f"reports/screenshots/{item.name}.png"
            )

            # Save screenshot
            page.screenshot(
                path=screenshot_path,
                full_page=True
            )

            # Attach screenshot in pytest-html
            extra = getattr(report, "extras", [])
            extra.append(
                extras.image(screenshot_path)
            )
            report.extras = extra

            # Attach screenshot in Allure
            allure.attach(
                page.screenshot(),
                name="screenshot-on-failure",
                attachment_type=allure.attachment_type.PNG
            )

            