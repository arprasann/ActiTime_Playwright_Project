"""
Test Case: Verify valid login page
Steps:
  1: Open the browser
  2: Enter the URL
  3: Enter the valid username and password
  4:Click on login button
  5:verify homepage displayed
"""
from playwright.sync_api import Page,expect
from pom.login_page import LoginPage
from time import  sleep
import pytest

@pytest.mark.sanity
def test_verify_valid_login_title_page(page:Page):
    loginPage = LoginPage(page)
    loginPage.verify_title(page,"actiTIME - Login")
    print("verify_valid_login_page title Test Case Executed Successfully...")

