
from selenium.webdriver.common.by import By


class LoginPage:
    textbox_email_id='Email'
    textbox_password_id='Password'
    button_login_xpath="//button[@type='submit']"
    button_logout_link_text="Logout"

    def __init__(self, driver):
        self.driver = driver

    def getemail(self, email):
        self.driver.find_element(By.ID, self.textbox_email_id).clear()
        self.driver.find_element(By.ID, self.textbox_email_id).send_keys(email)

    def getpassword(self, password):
        self.driver.find_element(By.ID, self.textbox_password_id).clear()
        self.driver.find_element(By.ID, self.textbox_password_id).send_keys(password)

    def clicklogin(self):
        self.driver.find_element(By.XPATH, self.button_login_xpath).click()

    def clicklogout(self):
        self.driver.find_element(By.LINK_TEXT, self.button_logout_link_text).click()




