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
from pom.Invalid_login_page import Invalid_LoginPage
from time import  sleep
from utillities.data_reader_util import read_csv_data
import pytest

csv_data = read_csv_data("testData/logindata.csv")

invalid_data = [csv_data[2]]

@pytest.mark.sanity
@pytest.mark.datadriven
@pytest.mark.parametrize("testName,username,password,expected", invalid_data)
def test_verify_valid_login_page(page:Page,testName,username,password,expected):
    loginPage = LoginPage(page)
    invalidLogPage = Invalid_LoginPage(page)
    sleep(5)
    loginPage.set_username(username)
    loginPage.set_password(password)
    loginPage.click_on_login_button()
    sleep(5)
    invalidLogPage.verify_error_msg()
    print("verify_valid_login_page =",expected)

