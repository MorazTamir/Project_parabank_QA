from selenium.webdriver.common.by import By
from logic.main_page import MainPage


class AccountsPage(MainPage):
    ACCOUNT_HEADER = '//*[@id="showOverview"]/h1'
    LOG_OUT_HREF = '//*[@id="leftPanel"]/ul/li[8]/a'
    OPEN_NEW_ACCOUNT_HREF = '//*[@id="leftPanel"]/ul/li[1]/a'
    UPDATE_CONTACT_INFO_HREF = '//*[@id="leftPanel"]/ul/li[6]/a'

    def __init__(self, driver):
        super().__init__(driver)
        self._account_header = self._driver.find_element(By.XPATH, self.ACCOUNT_HEADER)
        self._logout_btn_href = self._driver.find_element(By.XPATH, self.LOG_OUT_HREF)
        self._open_account_href = self._driver.find_element(By.XPATH, self.OPEN_NEW_ACCOUNT_HREF)
        self._update_info_href = self._driver.find_element(By.XPATH, self.UPDATE_CONTACT_INFO_HREF)

    def get_my_orders_text(self):
        return self._account_header.text
    def is_sign_out_button_visible(self):
        return self._logout_btn_href.is_displayed()
    def click_logout_button(self):
        self._logout_btn_href.click()
    def click_open_account_button(self):
        self._open_account_href.click()
    def click_update_info_button(self):
        self._update_info_href.click()
