from playwright.sync_api import Page, expect

class Enter_Time_Track_For:

    def __init__(self,page:Page):
        self.page = page
        self.time_track = page.locator("//div[text()='TIME-TRACK']")
        self.enter_timetrack_for_dropdown = page.locator("//input[@id='usersSelector.selectedUser']/following-sibling::input[1]")
        self.enter_time_track_record = page.locator("//span[text()='Mango3, Orange3']")
        self.save_changes = page.locator("#SubmitTTButton")


    def click_on_time_track(self):
        try:
            self.time_track.click()
        except:
            print("Time track filed is failed....")

    def click_on_enter_time_track_dropdown(self):
        try:
            self.enter_timetrack_for_dropdown.click()
        except:
            print("enter_timetrack_for_dropdown filed is failed....")

    def click_on_enter_time_track_record(self):
        try:
            self.enter_time_track_record.click()
        except:
            print("enter_time_track_record filed is failed....")

    def click_on_save_changes_button(self):
        try:
            self.save_changes.click()
        except:
            print("save_changes filed is failed....")