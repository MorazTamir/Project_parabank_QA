from selenium.webdriver.common.by import By

from infra.base_page import BasePage

class ContactPage(BasePage):
    CONTACT_HEADER = '//*[@id="rightPanel"]/h1'
    NAME_INPUT = '//*[@id="name"]'
    EMAIL_INPUT = '//*[@id="email"]'
    PHONE_INPUT = '//*[@id="phone"]'
    MSG_INPUT = '//*[@id="message"]'
    SUBMIT_INPUT_BTN = '//*[@id="contactForm"]/table/tbody/tr[5]/td[2]/input'
    ERROR_EMPTY_FIELD = '//*[@id="message.errors"]'

    def __init__(self, driver):
        super().__init__(driver)
        self._contact_header = self._driver.find_element(By.XPATH, self.CONTACT_HEADER)
        self._name_input = self._driver.find_element(By.XPATH, self.NAME_INPUT)
        self._email_input = self._driver.find_element(By.XPATH, self.EMAIL_INPUT)
        self._phone_input = self._driver.find_element(By.XPATH, self.PHONE_INPUT)
        self._msg_input = self._driver.find_element(By.XPATH, self.MSG_INPUT)
        self._submit_btn = self._driver.find_element(By.XPATH, self.SUBMIT_INPUT_BTN)

    def get_contact_header_text(self):
        return self._contact_header.text

    def name_fill_text(self, name):
        self._name_input.send_keys(name)

    def email_fill_text(self, email):
        self._email_input.send_keys(email)

    def phone_fill_text(self, phone):
        self._phone_input.send_keys(phone)

    def msg_fill_text(self, msg):
        self._msg_input.send_keys(msg)

    def click_submit_btn(self):
        self._submit_btn.click()

    def get_error_msg_text(self):
        return self._driver.find_element(By.XPATH, self.ERROR_EMPTY_FIELD).text