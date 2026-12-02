"""
Test Case: Verify valid login page
Steps:
  1: Open the browser
  2: Enter the URL
  3: Enter the valid username and password
  4:Click on login button
  5:verify homepage displayed
"""
import pytest
from playwright.sync_api import Page,expect
from pom.login_page import LoginPage
from time import  sleep

@pytest.mark.sanity
def test_verify_valid_login_page(page:Page):
    loginPage = LoginPage(page)
    loginPage.set_username("admin")
    loginPage.set_password("manager")
    loginPage.click_on_login_button()
    sleep(5)
    loginPage.verify_title(page,"actiTIME - Enter Time-Track")
    print("verify_valid_login_page Test Case Executed Successfully...")

