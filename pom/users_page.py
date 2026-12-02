from playwright.sync_api import Page, expect

class Users:

    def __init__(self, page:Page):
        self.page = page
        self.users = page.locator("//div[text()='USERS']")
        self.add_users = page.locator(".buttonText")
        self.firstname = page.locator("#userDataLightBox_firstNameField")
        self.lastname = page.locator("#userDataLightBox_lastNameField")
        self.emailTB = page.locator("#userDataLightBox_emailField")
        self.usernameTB = page.locator("#userDataLightBox_usernameField")
        self.passwordTB = page.locator("#userDataLightBox_passwordField")
        self.retype_passwordTB = page.locator("#userDataLightBox_passwordCopyField")
        self.create_user = page.locator("//span[text()='Create User']")
        self.cancel_create_user = page.locator("#userDataLightBox_cancelBtn")


    def click_on_users(self):
        try:
            self.users.click()
        except:
            print("Users button is failed....")

    def click_on_add_users(self):
        try:
            self.add_users.click()
        except:
            print("Add Users button is failed....")


    def click_on_cancel_create_users(self):
        try:
            self.cancel_create_user.click()
        except:
            print("cancel_create_user button is failed....")

    def click_on_create_users_button(self):
        try:
            self.create_user.click()
        except:
            print("create_users button is failed....")

    def set_first_name_TB(self,fn):
        try:
            self.firstname.fill(fn)
        except:
            print("firstname TextBox field is failed....")

    def set_last_name_TB(self,ln):
        try:
            self.lastname.fill(ln)
        except:
            print("lastname TextBox field is failed....")


    def set_email_TB(self,email):
        try:
            self.emailTB.fill(email)
        except:
            print("Email TextBox field is failed....")


    def set_username_name_TB(self,un):
        try:
            self.usernameTB.fill(un)
        except:
            print("Username TextBox field is failed....")


    def set_password_TB(self,pw):
        try:
            self.passwordTB.fill(pw)
        except:
            print("Password TextBox field is failed....")


    def set_reenter_password_TB(self, rpw):
        try:
            self.retype_passwordTB.fill(rpw)
        except:
            print("retype_password TextBox field is failed....")