from importlib.metadata import metadata

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.webdriver import WebDriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.wait import WebDriverWait

@pytest.fixture
def setup(browser):
    options = Options()
    options.add_argument("--disable-blink-features=AutomationControlled")
    if browser == "chrome":
        driver= webdriver.Chrome(options=options)
        print("Launcing chrome browser")
    elif browser == "Edge":
        driver = webdriver.Edge(options=options)
        print("Launcing Edge browser")
    driver.wait = WebDriverWait(driver,20)
    return driver


def pytest_addoption(parser):
    parser.addoption("--browser")    # this will get the value form CLI/hooks

@pytest.fixture
def browser(request):
    return request.config.getoption("--browser")   # this will return the browser value to setup method

#######################Pytest HTML Report#####################

# Hook for adding environment info to HTML report
import pytest

@pytest.mark.optionalhook
def pytest_metadata(metadata):
    metadata["Project Name"] = "2026"
    metadata["Module Name"] = "Customer"
    metadata["Tester"] = "Abhijit"

    metadata.pop("JAVA_HOME", None)
    metadata.pop("Plugins", None)


