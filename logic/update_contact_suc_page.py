from selenium.webdriver.common.by import By
from logic.main_page import MainPage


class UpdateContactSucPage(MainPage):


    UPDATE_CONTACT_INFO_LINK = '//a[@href="updateprofile.htm"]'
    PROFILE_UPDATE_SUCCESS_TITLE = '//*[@id="updateProfileResult"]/h1'
    MSG_UPDATE = '//*[@id="updateProfileResult"]/p'

    def __init__(self, driver):
        super().__init__(driver)
        self._update_contact_info_link = self._driver.find_element(By.XPATH, self.UPDATE_CONTACT_INFO_LINK)
        self._profile_update_title= self._driver.find_element(By.XPATH, self.PROFILE_UPDATE_SUCCESS_TITLE)
        self._msg_update_text = self._driver.find_element(By.XPATH, self.MSG_UPDATE)

    def _update_contact_info_link(self):
        self._update_contact_info_link.click()

    def get_title_header(self):
        return self._profile_update_title.text

    def get_msg_update_text(self):
        return self._msg_update_text.text
