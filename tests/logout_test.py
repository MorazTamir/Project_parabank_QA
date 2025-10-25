import unittest
from infra.browser_wrapper import BrowserWrapperClass
from logic.accounts_page import AccountsPage
from logic.login_page import LoginPage

class LogoutTest(unittest.TestCase):
    def setUp(self):
        self.browser = BrowserWrapperClass()
        self.driver = self.browser.get_driver('Chrome', 'https://parabank.parasoft.com/parabank/index.htm')

    def test_successful_logout(self):
        username = 'Avatar'
        password = 'Test123'
        login_page = LoginPage(self.driver)
        login_page.full_login_flow(username,password)
        accounts_page = AccountsPage(self.driver)

        accounts_page.click_logout_button()
        login_page2 = LoginPage(self.driver)
        self.assertTrue(login_page2.user_field_is_empty)

    def tearDown(self):
        self.driver.quit()
