#Navigate
import unittest
from infra.browser_wrapper import BrowserWrapperClass
from logic.about_page import AboutPage
from logic.main_page import MainPage

class NavigateLoginRegisterTest(unittest.TestCase):
    def setUp(self):
        self.browser = BrowserWrapperClass()
        self.driver = self.browser.get_driver('Chrome', 'https://parabank.parasoft.com/parabank/index.htm')

    def test_navigate_login_signup(self):
        main_page = MainPage(self.driver)
        main_page.click_about_icon()

        about_page = AboutPage(self.driver)
        self.assertEqual(about_page.get_about_title(), "ParaSoft Demo Website")
        self.assertIn("about", self.driver.current_url)

    def tearDown(self):
        self.driver.close()