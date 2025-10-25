import unittest
from infra.browser_wrapper import BrowserWrapperClass
from logic.accounts_page import AccountsPage
from logic.login_page import LoginPage
from logic.update_contact_suc_page import UpdateContactSucPage
from logic.update_contact_page import UpdateContactPage



class UpdateContactTest(unittest.TestCase):
    def setUp(self):
        self.browser = BrowserWrapperClass()
        self.driver = self.browser.get_driver('Chrome', 'https://parabank.parasoft.com/parabank/index.htm')

    def test_update_contact_page(self):
        username = 'Avatar'
        password = 'Test123'
        name = 'SpongeBob'

        login_page = LoginPage(self.driver)
        login_page.full_login_flow(username, password)
        accounts_page = AccountsPage(self.driver)
        accounts_page.click_update_info_button()

        update_contact_page = UpdateContactPage(self.driver)
        update_contact_page.fill_first_name(name)

        suc_update_page = UpdateContactSucPage(self.driver)
        # self.assertEqual(suc_update_page.get_title_header(), "Profile Updated")


    def tearDown(self):
        self.driver.quit()