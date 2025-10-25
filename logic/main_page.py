from selenium.webdriver.common.by import By
from infra.base_page import BasePage


class MainPage(BasePage):

    ABOUT_US_HREF = '//*[@id="headerPanel"]/ul[1]/li[2]/a'
    SERVICES_HREF = '//*[@id="headerPanel"]/ul[1]/li[3]/a'
    PRODUCTS_HREF = '//*[@id="headerPanel"]/ul[1]/li[4]/a'
    LOCATIONS_HREF = '//*[@id="headerPanel"]/ul[1]/li[5]/a'
    ADMIN_PAGE = '//*[@id="headerPanel"]/ul[1]/li[6]/a'
    HOME_ICON_HREF = '//*[@id="headerPanel"]/ul[2]/li[1]/a'
    ABOUT_ICON_HREF = '//*[@id="headerPanel"]/ul[2]/li[2]/a'
    CONTACT_ICON_HREF = '//*[@id="headerPanel"]/ul[2]/li[3]/a'

    def __init__(self, driver):
        super().__init__(driver)
        self._about_us_href = self._driver.find_element(By.XPATH, self.ABOUT_US_HREF)
        self._services_href = self._driver.find_element(By.XPATH, self.SERVICES_HREF)
        self._products_href = self._driver.find_element(By.XPATH, self.PRODUCTS_HREF)
        self._locations_href = self._driver.find_element(By.XPATH, self.LOCATIONS_HREF)
        self._admin_page = self._driver.find_element(By.XPATH, self.ADMIN_PAGE)
        self._home_icon = self._driver.find_element(By.XPATH, self.HOME_ICON_HREF)
        self._about_icon = self._driver.find_element(By.XPATH, self.ABOUT_ICON_HREF)
        self._contact_icon = self._driver.find_element(By.XPATH, self.CONTACT_ICON_HREF)

    def click_about_us(self):
        self._about_us_href.click()

    def click_services(self):
        self._services_href.click()

    def click_products(self):
        self._products_href.click()

    def click_locations(self):
        self._locations_href.click()

    def click_admin(self):
        self._admin_page.click()

    def click_home_icon(self):
        self._home_icon.click()

    def click_about_icon(self):
        self._about_icon.click()

    def click_contact_icon(self):
        self._contact_icon.click()
