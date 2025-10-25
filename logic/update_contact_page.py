from selenium.webdriver.common.by import By
from logic.main_page import MainPage


class UpdateContactPage(MainPage):

    TITLE_UPDATE = '//*[@id="updateProfileForm"]/h1'
    FIRST_NAME_INPUT = '//*[@id="customer.firstName"]'
    LAST_NAME_INPUT = '//*[@id="customer.lastName"]'
    ADDRESS_INPUT = '//*[@id="customer.address.street"]'
    CITY_INPUT = '//*[@id="customer.address.city"]'
    STATE_INPUT = '//*[@id="customer.address.state"]'
    ZIP_INPUT = '//*[@id="customer.address.zipCode"]'
    PHONE_INPUT = '//*[@id="customer.phoneNumber"]'
    UPDATE_PROFILE_BUTTON = '//*[@id="updateProfileForm"]/form/table/tbody/tr[8]/td[2]/input'

    def __init__(self, driver):
        super().__init__(driver)
        self._first_name_input = self._driver.find_element(By.XPATH, self.FIRST_NAME_INPUT)
        self._last_name_input = self._driver.find_element(By.XPATH, self.LAST_NAME_INPUT)
        self._address_input = self._driver.find_element(By.XPATH, self.ADDRESS_INPUT)
        self._city_input = self._driver.find_element(By.XPATH, self.CITY_INPUT)
        self._state_input = self._driver.find_element(By.XPATH, self.STATE_INPUT)
        self._zip_input = self._driver.find_element(By.XPATH, self.ZIP_INPUT)
        self._phone_input = self._driver.find_element(By.XPATH, self.PHONE_INPUT)
        self._update_profile_button = self._driver.find_element(By.XPATH, self.UPDATE_PROFILE_BUTTON)


    def fill_first_name(self, name):
        self._first_name_input.clear()
        self._first_name_input.send_keys(name)

    def fill_last_name(self, last_name):
        self._last_name_input.clear()
        self._last_name_input.send_keys(last_name)

    def fill_address(self, address):
        self._address_input.clear()
        self._address_input.send_keys(address)

    def fill_city(self, city):
        self._city_input.clear()
        self._city_input.send_keys(city)

    def fill_state(self, state):
        self._state_input.clear()
        self._state_input.send_keys(state)

    def fill_zip(self, zip_code):
        self._zip_input.clear()
        self._zip_input.send_keys(zip_code)

    def fill_phone(self, phone):
        self._phone_input.clear()
        self._phone_input.send_keys(phone)

    def click_update_profile_button(self):
        self._update_profile_button.click()

    def full__update_profile_flow(self, firstname, lastname, address, city, state, zipcode, phone):
        self.fill_first_name(firstname)
        self.fill_last_name(lastname)
        self.fill_address(address)
        self.fill_city(city)
        self.fill_state(state)
        self.fill_zip(zipcode)
        self.fill_phone(phone)
        self.click_update_profile_button()