from playwright.sync_api import Page, expect

class LoginPage:

#Declartion and Initialization inside the constructor
    def __init__(self, page:Page):
        self.page = page
        self.usernameTB = page.locator("#username")
        self.passwordTB = page.locator("input[name='pwd']")
        self.checkBox = page.locator("#keepLoggedInCheckBox")
        self.loginButton = page.locator("#loginButton")


    #Utilization[Inside the Methods]
    def set_username(self,un):
        try:
            self.usernameTB.fill("") #Clear the text inside the textBox
            self.usernameTB.fill(un)
        except:
            print("Text is not filled in username textbox")

    def set_password(self,pw):
        try:
            self.passwordTB.fill("") #Clear the text inside the textBox
            self.passwordTB.fill(pw)
        except:
            print("Text is not filled in Password textbox")

    def click_on_checkBox(self):
        try:
            if self.checkBox.is_visible():
                self.checkBox.check()
            else:
                print("False: CheckBox is Not visible...")
            expect(self.checkBox).to_be_checked(timeout=3000)
        except:
            print("CheckBox field is failed...")


    def click_on_login_button(self):
        try:
            if self.loginButton.is_enabled():
                 self.loginButton.click()
            else:
                print("False:Login Button is disabled...")
        except:
            print("Login button is failed..")

#This method purpose verify title based on the screen
    def verify_title(self,page:Page,eTitle):
        aTitle = page.title()
        try:
            print("Actual Title:",aTitle)
            expect(page).to_have_title(eTitle)
            if aTitle == eTitle:
                print("ATitle=",aTitle,"and","Expected Title",eTitle,"title matched successfully...")
        except:
            print("Failed: Title verification")
            print("ATitle=", aTitle, "and", "Expected Title", eTitle, "title not matched...")
            raise ModuleNotFoundError







