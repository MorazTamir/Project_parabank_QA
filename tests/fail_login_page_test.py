import unittest
from infra.browser_wrapper import BrowserWrapperClass
from logic.fail_login_page import FailLoginPage
from logic.login_page import LoginPage

class LoginTest(unittest.TestCase):
    def setUp(self):
        self.browser = BrowserWrapperClass()
        self.driver = self.browser.get_driver('Chrome', 'https://parabank.parasoft.com/parabank/index.htm')

    def test_fail_login(self):
        username = 'SpongeBob'
        password = 'Test1234'
        login_page = LoginPage(self.driver)
        login_page.fill_user_input(username)
        login_page.fill_password_user_input(password)

        login_page.click_login_button()

        fail_login_page = FailLoginPage(self.driver)
        self.assertEqual(fail_login_page.get_header_text(), "Error!")
        self.assertEqual(fail_login_page.get_error_text(), "The username and password could not be verified.")

    def tearDown(self):
        self.driver.quit()