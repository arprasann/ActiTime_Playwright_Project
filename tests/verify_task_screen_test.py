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
from pom.tasks_page import Tasks
from pom.logout_page import HomePage
from time import  sleep
from utillities.random_data_util import RandomDataUtil

def test_verify_filter_taskBy_Name_page(page:Page):
    loginPage = LoginPage(page)
    tasks = Tasks(page)
    homePage = HomePage(page)
    random = RandomDataUtil()
    loginPage.set_username("admin")
    loginPage.set_password("manager")
    loginPage.click_on_login_button()
    sleep(5)
    tasks.clickOnTask()
    tasks.enter_filter_task_Name(random.get_random_city())
    sleep(5)
    tasks.clickOn_Apply_Filter()
    sleep(5)
    homePage.clickOn_Logout_Button()
    print("Sucessfully Filter task by name Test cases Executed...")
