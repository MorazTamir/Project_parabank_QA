from selenium.webdriver.common.by import By
from logic.main_page import MainPage


class AboutPage(MainPage):
    ABOUT_TITLE = '//*[@id="rightPanel"]/h1'
    ABOUT_TEXT = '//*[@id="rightPanel"]/p[1]'

    def __init__(self, driver):
        super().__init__(driver)
        self._about_title = self._driver.find_element(By.XPATH, self.ABOUT_TITLE)
        self._about_text = self._driver.find_element(By.XPATH, self.ABOUT_TEXT)

    def get_about_title(self):
        return self._about_title.text
    def get_about_text(self):
        return self._about_text.text
