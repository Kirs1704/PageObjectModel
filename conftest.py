from selenium import webdriver
from selenium.webdriver.chrome.options import Options
import pytest

@pytest.fixture(scope='session')
def browser():
    options = Options()
    options.add_argument('--start-maximized')
    chrome_driver = webdriver.Chrome(options=options)
    return chrome_driver

