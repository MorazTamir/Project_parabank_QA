from selenium.webdriver.chrome import webdriver
from selenium.webdriver.common.by import By
from infra.base_page import BasePage


class WelcomePage(BasePage):
    WELCOME_HEADER = '//*[@id="rightPanel"]/h1'
    MSG_TEXT = '//*[@id="rightPanel"]/p'
    SMALL_HEADER = '//*[@id="leftPanel"]/p'
    LOGOUT_HREF = '//*[@id="leftPanel"]/ul/li[8]/a'

    def __init__(self, driver):
        super().__init__(driver)
        self._welcome_header = self._driver.find_element(By.XPATH, self.WELCOME_HEADER)
        self._msg_text = self._driver.find_element(By.XPATH, self.MSG_TEXT)
        self._small_header = self._driver.find_element(By.XPATH, self.SMALL_HEADER)
        self._logout_href = self._driver.find_element(By.XPATH, self.LOGOUT_HREF)

    def get_welcome_header(self):
        return self._welcome_header.text()

    def get_msg_text(self):
        return self._msg_text.text

    def get_small_header(self):
        return self._small_header.text

    def get_logout_href(self):
        return self._logout_href.text

    def click_logout_href(self):
        return self._logout_href.click()
