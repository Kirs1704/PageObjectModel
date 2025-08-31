from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage
from pages.locators import login_locators as loc

class CustomerLogin(BasePage):
    target_page_url = '/customer/account/login'

    def try_to_login(self, login, passw):
        wait = WebDriverWait(self.browser, 10)
        pop_up = wait.until(EC.visibility_of_element_located(loc.consent))
        pop_up.click()
        email = self.find(loc.email_field)
        password = self.find(loc.password_field)
        button = self.find(loc.button_to_click)
        email.send_keys(login)
        password.send_keys(passw)
        button.click()
        wait = WebDriverWait(self.browser, 10)
        assertion_message = wait.until(EC.visibility_of_element_located(loc.message))
        return assertion_message