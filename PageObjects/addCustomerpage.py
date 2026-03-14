import time
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
from PageObjects.basepage import BasePage

class AddCustomerPage(BasePage):
    lnkCustomer_menu_xpath="//a[@href='#']//p[contains(text(),'Customers')]"
    lnkCustomer_menuitem_xpath="//a[@href='/Admin/Customer/List']//p[contains(text(),'Customers')]"
    btn_addnew_xpath="//a[normalize-space()='Add new']"
    txt_email_id="Email"
    txt_password_id="Password"
    txt_first_name="FirstName"
    txt_last_name="LastName"
    rb_gendermale_id="Gender_Male"
    rb_genderfemale_id="Gender_Female"
    txt_company_id="Company"
    txt_Customer_roles_xpath="(//ul[@class='select2-selection__rendered'])[1]"
    listItemAdministrative_xpath="//li[@title='Administrators']"
    listitemForumModerators_xpath="//li[@title='Forum Moderators']"
    listitemRegistred_xpath="//li[@title='Registered']"
    listitemGuests_xpath = "//li[@title='Guests']"
    listitemVendors_xpath = "//li[@title='Vendors']"
    drpmngr_xpath="//select[@id='VendorId']"
    btn_save_xpath="//button[@name='save']"

    def __init__(self, driver):
        super().__init__(driver)

    def clickmenucustomer(self):
        self.wait_for_click((By.XPATH,self.lnkCustomer_menu_xpath)).click()

    def clickmenuitem(self):
        self.wait_for_click((By.XPATH,self.lnkCustomer_menuitem_xpath)).click()

    def clickaddnewButton(self):
        self.wait_for_click((By.XPATH, self.btn_addnew_xpath)).click()

    def addemail(self, email):
        self.wait_for_visibility((By.ID, self.txt_email_id)).send_keys(email)

    def addpassword(self, password):
        self.wait_for_visibility((By.ID, self.txt_password_id)).send_keys(password)

    def addfirstname(self, firstname):
        self.wait_for_visibility((By.ID, self.txt_first_name)).send_keys(firstname)

    def addlastname(self, lastname):
        self.wait_for_visibility((By.ID, self.txt_last_name)).send_keys(lastname)

    def selectgender(self, gender):
        if gender == "Male":
            self.wait_for_click((By.ID, self.rb_gendermale_id)).click()
        elif gender == "Female":
            self.wait_for_click((By.ID, self.rb_genderfemale_id)).click()

    def addCompanyname(self, company):
        self.wait_for_visibility((By.ID, self.txt_company_id)).send_keys(company)

    def selectCustomerroles(self,role):
        self.wait_for_click((By.XPATH, self.txt_Customer_roles_xpath)).click()
        time.sleep(3)
        if role=="Registered":
            self.listsitem=self.wait_for_visibility((By.XPATH,self.listitemRegistred_xpath))

        elif role=="Administrators":
            self.listsitem=self.wait_for_visibility((By.XPATH,self.listItemAdministrative_xpath))
        elif role=="Forum Moderators":
            self.listsitem = self.wait_for_visibility((By.XPATH,self.listitemForumModerators_xpath))
        elif role=="Guests":
            time.sleep(3)
            self.driver.find_element(By.XPATH,"//li[@title='Registered']//span[@role='presentation'][normalize-space()='×']").click()
            self.listsitem = self.wait_for_visibility((By.XPATH,self.listitemGuests_xpath))
        elif role == "Vendors":
            self.listsitem =self.wait_for_visibility((By.XPATH,self.listitemVendors_xpath))
        else:
            self.listsitem = self.wait_for_visibility((By.XPATH,self.listitemGuests_xpath))
        time.sleep(3)
        #self.listsitem.click()
        self.driver.execute_script("arguments[0].click();", self.listsitem)

    def selectmanagerofvendor(self, value):
        drpmanager = self.wait_for_visibility((By.XPATH, self.drpmngr_xpath))
        Select(drpmanager).select_by_visible_text(value)

    def clickSaveButton(self):
        self.wait_for_click((By.XPATH, self.btn_save_xpath)).click()














