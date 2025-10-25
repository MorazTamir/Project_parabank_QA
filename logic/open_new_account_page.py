from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

from infra.base_page import BasePage
from logic.main_page import MainPage


class OpenNewAccountPage(BasePage):
    OPEN_ACCOUNT_TITLE = '//*[@id="openAccountForm"]/h1'
    ACCOUNT_TYPE_SELECT = '//*[@id="type"]'
    ACCOUNT_ID_SELECT = '//*[@id="fromAccountId"]'
    OPEN_BTN_INPUT = '//*[@id="openAccountForm"]/form/div/input'


    def __init__(self, driver):
        super().__init__(driver)
        self._open_account_title = self._driver.find_element(By.XPATH, self.OPEN_ACCOUNT_TITLE)
        self._account_type_select = self._driver.find_element(By.XPATH, self.ACCOUNT_TYPE_SELECT)
        self._account_id_select = self._driver.find_element(By.XPATH, self.ACCOUNT_ID_SELECT)
        self._open_btn_input = self._driver.find_element(By.XPATH, self.OPEN_BTN_INPUT)

    def get_about_title(self):
        return self._open_account_title.text

    def select_account_type_savings(self):
        self._account_type_select.click()
        select = Select(self._account_type_select)
        select.select_by_visible_text("SAVINGS")

    def select_account_id(self):
        self._account_id_select.click()
        select = Select(self._account_id_select)
        select.select_by_index(0)

    def click_open_btn_input(self):
        self._open_btn_input.click()