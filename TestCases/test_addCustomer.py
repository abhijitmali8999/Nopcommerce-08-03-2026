import string
import random
from PageObjects.Loginpage import LoginPage
from selenium import webdriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
import os
from Utilities.Readproperties import Readconfig
from Utilities.Customlogger import Loggen
from PageObjects.addCustomerpage import AddCustomerPage

class Test_003_AddCustomer:
    baseurl = Readconfig.getApplicationUrl()
    email = Readconfig.getEmail()
    password = Readconfig.getPassword()
    logger = Loggen.loggen()

    def test_addcustomer(self,setup):
        self.logger.info("******************Test_003_AddCustomer*****************")
        self.logger.info("******************Verifying login test***********")
        self.driver = setup
        self.driver.get(self.baseurl)
        l = LoginPage(self.driver)
        l.getemail(self.email)
        l.getpassword(self.password)
        l.clicklogin()
        self.logger.info("******************Login Sucessfull**************")
        addcust=AddCustomerPage(self.driver)
        addcust.clickmenucustomer()
        addcust.clickmenuitem()
        addcust.clickaddnewButton()

        self.logger.info("******************Providing Customer INformation***************")
        self.email= random_generator() + "@gmail.com"
        addcust.addemail(self.email)
        addcust.addpassword('test123')
        addcust.addfirstname('Abhijit')
        addcust.addlastname('Mali')
        addcust.selectgender('Male')
        addcust.addlastname('Samrudh')
        addcust.selectCustomerroles('Guest')
        addcust.selectmanagerofvendor('Vendor 1')
        addcust.clickSaveButton()
        self.logger.info("******************saving customer information***************")

        self.logger.info("******************Add customer validation started***********")

        #self.msg=self.driver.find_element(By.TAG_NAME, "body").text
        self.msg = self.driver.wait.until(
            EC.visibility_of_element_located((By.TAG_NAME, "body"))
        ).text
        print(self.msg)
        if "The new customer has been added successfully." in self.msg:
            assert True==True
            self.logger.info("******************Add customer Test passed***********")
        else:
            self.driver.save_screenshot(os.getcwd() + "/Screenshots/addcustomer.png")
            self.logger.error("******************Add customer Test Failed***********")
            assert True==False
        self.driver.close()
        self.logger.info("***************Ending Home page Title Test**************")

def random_generator(size=8, chars=string.ascii_lowercase + string.digits):
    return ''.join(random.choice(chars) for x in range(size))

