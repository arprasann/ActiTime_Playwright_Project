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
from utillities.data_reader_util import read_excel_data
import pytest

excel_data = read_excel_data("testData/logindata.xlsx")

valid_login_test_case = [excel_data[0]]

@pytest.mark.sanity
@pytest.mark.datadriven
@pytest.mark.parametrize("testName,username,password,expected", valid_login_test_case)
def test_verify_valid_login_page(page:Page,testName,username,password,expected):
    loginPage = LoginPage(page)
    sleep(5)
    loginPage.set_username(username)
    loginPage.set_password(password)
    loginPage.click_on_login_button()
    sleep(5)
    loginPage.verify_title(page,"actiTIME - Enter Time-Track")
    print("verify_valid_login_page =",expected)

