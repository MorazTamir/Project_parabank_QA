from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from logic.main_page import MainPage


class AccountOpenedSuccessPage(MainPage):
    ACCOUNT_TITLE = '//*[@id="openAccountResult"]/h1'
    MSG_TEXT = '//*[@id="openAccountResult"]/p[1]'
    TIMEOUT = 20

    def __init__(self, driver):
        super().__init__(driver)

        pass

    def get_account_header(self):
        locator = (By.XPATH, self.ACCOUNT_TITLE)

        WebDriverWait(self._driver, self.TIMEOUT).until(
            EC.visibility_of_element_located(locator)
        )

        return self._driver.find_element(locator).text

    def get_msg_text(self):
        locator = (By.XPATH, self.MSG_TEXT)
        WebDriverWait(self._driver, self.TIMEOUT).until(
            EC.visibility_of_element_located(locator)
        )

        return self._driver.find_element(locator).text