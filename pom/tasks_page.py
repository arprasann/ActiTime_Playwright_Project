from playwright.sync_api import Page, expect

class Tasks:

    def __init__(self,page:Page):
        self.page = page
        self.tasks = page.locator("//div[text()='TASKS']")
        self.filter_task_ByName = page.locator("input[name='visiableFilterString']")
        self.apply_filter = page.locator("#tasksFilterSubmitButton")


    def clickOnTask(self):
        try:
            self.tasks.click()
        except:
            print("Task filed is failed....")

    def enter_filter_task_Name(self,ftn):
        try:
            self.filter_task_ByName.fill(ftn)
        except:
            print("Filter Task Name filed is failed....")

    def clickOn_Apply_Filter(self):
        try:
            self.apply_filter.click()
        except:
            print("Apply Filter Task filed is failed....")