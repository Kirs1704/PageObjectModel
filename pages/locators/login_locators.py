from selenium.webdriver.common.by import By

email_field = (By.ID, 'email')
password_field = (By.ID, 'pass')
button_to_click = (By.ID, 'send2')
consent = (By.XPATH, '//p[text()="Consent"]')
message = (By.XPATH, '//div[contains(text(), "was incorrect")]')