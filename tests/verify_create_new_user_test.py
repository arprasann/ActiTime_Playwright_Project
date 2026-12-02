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
from pom.reports_page import Reports
from pom.users_page import Users
from pom.logout_page import HomePage
from time import  sleep
from utillities.random_data_util import RandomDataUtil
import pytest

@pytest.mark.sanity
def test_verify_create_new_user_page(page:Page):
    loginPage = LoginPage(page)
    user = Users(page)
    homePage = HomePage(page)
    random_data = RandomDataUtil()
    loginPage.set_username("admin")
    loginPage.set_password("manager")
    loginPage.click_on_login_button()
    sleep(5)
    user.click_on_users()
    user.click_on_add_users()
    user.set_first_name_TB(random_data.get_first_name())
    user.set_last_name_TB(random_data.get_last_name())
    user.set_email_TB(random_data.get_email())
    user.set_username_name_TB(random_data.get_username())
    user.set_password_TB("abc123@!#")
    user.set_reenter_password_TB("abc123@!#")
    sleep(5)
    user.click_on_create_users_button()
    sleep(5)
    homePage.clickOn_Logout_Button()
    print("Sucessfully Download Report Test cases Executed...")
