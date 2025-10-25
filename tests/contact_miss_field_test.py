import unittest
from infra.browser_wrapper import BrowserWrapperClass
from logic.contact_page import ContactPage
from logic.main_page import MainPage

class ContactMissTest(unittest.TestCase):
    def setUp(self):
        self.browser = BrowserWrapperClass()
        self.driver = self.browser.get_driver('Chrome', 'https://parabank.parasoft.com/parabank/index.htm')

    def test_miss_field_contact(self):
        name = 'SpongeBob'
        email = 'lipem40638@etenx.com'
        phone = '0510000001'
        msg = ''

        main_page = MainPage(self.driver)
        main_page.click_contact_icon()

        contact_page = ContactPage(self.driver)
        contact_page.name_fill_text(name)
        contact_page.email_fill_text(email)
        contact_page.phone_fill_text(phone)
        contact_page.msg_fill_text(msg)

        contact_page.click_submit_btn()

        contact_page_refresh= ContactPage(self.driver)
        self.assertEqual(contact_page_refresh.get_error_msg_text(), "Message is required.")

    def tearDown(self):
        self.driver.quit()