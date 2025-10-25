from selenium.webdriver.common.by import By

from logic.main_page import MainPage

class FailLoginPage(MainPage):
    FAIL_HEADER = '//*[@id="rightPanel"]/h1'
    ERROR_TEXT = '//*[@id="rightPanel"]/p'

    def __init__(self, driver):
        super().__init__(driver)
        self._fail_header = self._driver.find_element(By.XPATH, self.FAIL_HEADER)
        self._error_text = self._driver.find_element(By.XPATH, self.ERROR_TEXT)

    def get_header_text(self):
        return self._fail_header.text

    def get_error_text(self):
        return self._error_text.text