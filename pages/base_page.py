from selenium.webdriver.remote.webdriver import WebDriver
from conftest import browser


class BasePage:
    base_url = 'https://magento.softwaretestingboard.com/'
    target_page_url = None

    def __init__(self, browser: WebDriver):
        self.browser = browser

    def open_page(self):
        self.browser.get(f'{self.base_url}{self.target_page_url}')

    def find(self, locator: tuple):
       return self.browser.find_element(*locator)