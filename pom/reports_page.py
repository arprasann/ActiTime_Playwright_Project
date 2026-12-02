from playwright.sync_api import Page, expect
from time import  sleep

class Reports:

    def __init__(self,page:Page):
        self.page = page
        self.reports = page.locator("//div[text()='REPORTS']")
        self.new_report = page.locator("//span[text()='New Report']")
        self.configure_report_parameter = page.locator("#configureReportParametersButton")
        self.generate_HTML_report = page.locator("#applyReportConfiguration")
        self.export_To_csv = page.locator("(//td[contains(text(),'Export to CSV')])[2]")


    def click_on_reports(self):
       if self.reports.is_enabled():
           self.reports.click()
       else:
           print("False: Reports button is not enabled...")

    def click_on_new_report(self):
       if self.new_report.is_enabled():
           self.new_report.click()
       else:
           print("False: New Report button is not enabled...")


    def click_on_configure_reportPara(self):
       if self.configure_report_parameter.is_enabled():
           self.configure_report_parameter.click()
       else:
           print("False: configure_report_parameter button is not enabled...")

    def click_on_generate_HTML_report(self):
       if self.generate_HTML_report.is_enabled():
           self.generate_HTML_report.click()
       else:
           print("False: Generate HTML report button is not enabled...")

    def click_on_export_to_csv(self):
        try:
            if  self.export_To_csv.is_enabled():
                self.export_To_csv.click()
        except:
            print("Getting Exception..")

    def wait_for_some_seconds(self):
        sleep(3)
