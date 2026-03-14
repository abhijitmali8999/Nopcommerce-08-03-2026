from PageObjects.Loginpage import LoginPage
from selenium.webdriver.support import expected_conditions as EC
import os
from Utilities.Readproperties import Readconfig
from Utilities.Customlogger import Loggen
class Test_001_Login:
    baseurl=Readconfig.getApplicationUrl()
    email=Readconfig.getEmail()
    password=Readconfig.getPassword()
    logger=Loggen.loggen()

    def test_homepagetitle(self,setup):
        self.logger.info("******************Test_001_Login*****************")
        self.logger.info("******************Verifying homepage title*************")
        self.driver=setup
        self.driver.get(self.baseurl)
        act_title=self.driver.title
        if act_title=='nopCommerce demo store. Login':
            self.logger.info("******************Homepage title test is pass*************")
            self.driver.close()
            assert True
        else:
            self.driver.save_screenshot(os.getcwd() + "/Screenshots/loginpage.png")
            self.driver.close()
            self.logger.error("******************homepage title test is fail**************")
            assert False



    def test_login(self,setup):
        self.logger.info("******************Verifying login test***********")
        self.driver=setup
        self.driver.get(self.baseurl)
        l=LoginPage(self.driver)
        l.getemail(self.email)
        l.getpassword(self.password)
        l.clicklogin()
        self.driver.wait.until(EC.title_contains("Dashboard"))
        act_title=self.driver.title
        print("Actual title is:",act_title)
        if act_title=='Dashboard / nopCommerce administration':
            assert True
            self.driver.close()
            self.logger.info("****************** login test is pass**************")
        else:
            self.driver.save_screenshot(os.getcwd() + "/Screenshots/dashboard.png")
            self.driver.close()
            self.logger.error("****************** login test is fail**************")
            assert False

