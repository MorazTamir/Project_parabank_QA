import unittest
from infra.browser_wrapper import BrowserWrapperClass
from logic.accounts_page import AccountsPage
from logic.login_page import LoginPage

class LoginTest(unittest.TestCase):
    def setUp(self):
        self.browser = BrowserWrapperClass()
        self.driver = self.browser.get_driver('Chrome', 'https://parabank.parasoft.com/parabank/index.htm')

    def test_successful_login(self):
        username = 'Avatar'
        password = 'Test123'
        login_page = LoginPage(self.driver)
        login_page.fill_user_input(username)
        login_page.fill_password_user_input(password)

        login_page.click_login_button()

        accounts_page = AccountsPage(self.driver)
        self.assertEqual(accounts_page.get_my_orders_text(), "Accounts Overview")
        #self.assertTrue(accounts_page.is_sign_out_href_visible())

    def tearDown(self):
        self.driver.quit()