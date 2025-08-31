from pages.customer_login import CustomerLogin

def test_error_login(browser):
    login_page = CustomerLogin(browser)
    login_page.open_page()
    assertion_message = login_page.try_to_login('sometestuser@mail.com', '123Password')
    error_message = 'The account sign-in was incorrect or your account is disabled temporarily. Please wait and try again later.'
    assert assertion_message.text == error_message


