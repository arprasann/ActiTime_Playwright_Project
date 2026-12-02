from playwright.sync_api import Page, expect


class HomePage:
    def __init__(self, page:Page):
        self.page = page
        self.logout_button = page.locator("#logoutLink")



    def clickOn_Logout_Button(self):
        try:
            self.logout_button.click()
        except:
            print("Logout field is failed...")
