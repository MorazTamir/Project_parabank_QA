from selenium.webdriver.chrome import webdriver
from selenium.webdriver.common.by import By
from logic.main_page import MainPage


class SucContactPage(MainPage):
    CONTACT_TITLE = '//*[@id="rightPanel"]/h1'
    MSG_TEXT = '//*[@id="rightPanel"]/p[2]'

    def __init__(self, driver):
        super().__init__(driver)
        self._contact_title = self._driver.find_element(By.XPATH, self.CONTACT_TITLE)
        self._msg_text = self._driver.find_element(By.XPATH, self.MSG_TEXT)

    def get_welcome_header(self):
        return self._contact_title.text

    def get_msg_text(self):
        return self._msg_text.text