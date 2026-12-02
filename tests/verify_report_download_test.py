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
from pom.logout_page import HomePage
from time import  sleep

def test_verify_download_report_page(page:Page):
    loginPage = LoginPage(page)
    rep = Reports(page)
    homePage = HomePage(page)
    loginPage.set_username("admin")
    loginPage.set_password("manager")
    loginPage.click_on_login_button()
    sleep(5)
    rep.click_on_reports()
    rep.click_on_new_report()
    rep.click_on_configure_reportPara()
    rep.click_on_generate_HTML_report()
    rep.click_on_export_to_csv()
    sleep(5)
    homePage.clickOn_Logout_Button()
    print("Sucessfully Download Report Test cases Executed...")
