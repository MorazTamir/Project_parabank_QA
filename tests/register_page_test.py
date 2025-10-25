import unittest
from infra.browser_wrapper import BrowserWrapperClass
from logic.register_page import RegisterPage
from logic.welcome_page import WelcomePage


class RegisterPageTest(unittest.TestCase):
    def setUp(self):
        self.browser = BrowserWrapperClass()
        self.driver = self.browser.get_driver('Chrome', 'https://parabank.parasoft.com/parabank/register.htm')

    def test_successful_register(self):
        first_name = 'SpongeBob5'
        last_name = 'SquarePants'
        address = 'Paris'
        city = 'Bikini'
        state = 'Bottom'
        zip_code = '12345'
        phone_number = '0501234567'
        ssn = '0101010101'
        username = 'SpongeBob5'
        password = 'Test1234'
        confirm_password = 'Test1234'

        register_page = RegisterPage(self.driver)
        register_page.fill_first_name(first_name)
        register_page.fill_last_name(last_name)
        register_page.fill_address(address)
        register_page.fill_city(city)
        register_page.fill_state(state)
        register_page.fill_zip(zip_code)
        register_page.fill_phone(phone_number)
        register_page.fill_ssn(ssn)
        register_page.fill_username(username)
        register_page.fill_password(password)
        register_page.fill_confirm_password(confirm_password)

        #ACT
        register_page.click_register_signup()

        # Assert
        # welcome_page = WelcomePage(self.driver)
        # self.assertEqual(welcome_page.get_welcome_header(), f"Welcome {username}")
        # self.assertEqual(welcome_page.get_msg_text(), "Your account was created successfully. You are now logged in.")

    def tearDown(self):
        self.driver.quit()
