from playwright.sync_api import Page, expect

class Invalid_LoginPage:

#Declartion and Initialization inside the constructor
    def __init__(self, page:Page):
        self.page = page
        self.error_Msg = page.locator("//span[text()='Username or Password is invalid. Please try again.']")


    #Utilization[Inside the Methods]
    def verify_error_msg(self):
        expect(self.error_Msg).to_be_visible(timeout=5000)







