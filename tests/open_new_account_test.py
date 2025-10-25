import unittest
from infra.browser_wrapper import BrowserWrapperClass
from logic.account_opened_succsses_page import AccountOpenedSuccessPage
from logic.accounts_page import AccountsPage
from logic.login_page import LoginPage
from logic.open_new_account_page import OpenNewAccountPage


class OpenNewAccountTest(unittest.TestCase):
    def setUp(self):
        self.browser = BrowserWrapperClass()
        self.driver = self.browser.get_driver('Chrome', 'https://parabank.parasoft.com/parabank/index.htm')

    def test_new_account(self):
        username = 'Avatar'
        password = 'Test123'
        login_page = LoginPage(self.driver)
        login_page.full_login_flow(username,password)

        accounts_page = AccountsPage(self.driver)
        accounts_page.click_open_account_button()

        open_new_account_page = OpenNewAccountPage(self.driver)
        open_new_account_page.select_account_type_savings()
        open_new_account_page.select_account_id()

        open_new_account_page.click_open_btn_input()
        self.driver.implicitly_wait(10)

        account_success_page = AccountOpenedSuccessPage(self.driver)

    #     self.assertEqual(account_success_page.get_account_header(), "Account Opened!")
    #     self.assertEqual(account_success_page.get_msg_text(), "Congratulations, your account is now open.")

    def tearDown(self):
        self.driver.quit()
