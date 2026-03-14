from selenium.webdriver.support import expected_conditions as EC

class BasePage:

    def __init__(self, driver):
        self.driver = driver

    def wait_for_click(self, locator):
        return self.driver.wait.until(
            EC.element_to_be_clickable(locator)
        )

    def wait_for_visibility(self, locator):
        return self.driver.wait.until(
            EC.visibility_of_element_located(locator)
        )