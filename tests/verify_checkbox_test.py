from playwright.sync_api import Page, expect
from pom.login_page import LoginPage
from time import sleep


def test_verify_checkbox(page:Page):
    logPage = LoginPage(page)

    logPage.click_on_checkBox()
    sleep(3)


