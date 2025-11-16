import os
import pytest
from selenium import webdriver
from selenium.webdriver.common.desired_capabilities import DesiredCapabilities


@pytest.fixture(scope='session')
def driver():
    host = os.environ.get('SELENIUM_HOST', 'localhost')
    url = f'http://{host}:4444/wd/hub'
    caps = DesiredCapabilities.CHROME.copy()
    driver = webdriver.Remote(command_executor=url, desired_capabilities=caps)
    yield driver
    driver.quit()