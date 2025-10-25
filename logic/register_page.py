from selenium.webdriver.common.by import By
from logic.main_page import MainPage


class RegisterPage(MainPage):
    FIRST_NAME_INPUT = '//*[@id="customer.firstName"]'
    LAST_NAME_INPUT = '//*[@id="customer.lastName"]'
    ADDRESS_INPUT = '//*[@id="customer.address.street"]'
    CITY_INPUT = '//*[@id="customer.address.city"]'
    STATE_INPUT = '//*[@id="customer.address.state"]'
    ZIP_INPUT = '//*[@id="customer.address.zipCode"]'
    PHONE_INPUT = '//*[@id="customer.phoneNumber"]'
    SSN_INPUT = '//*[@id="customer.ssn"]'
    USERNAME_INPUT = '//*[@id="customer.username"]'
    PASSWORD_INPUT = '//*[@id="customer.password"]'
    CONFIRM_PASSWORD_INPUT = '//*[@id="repeatedPassword"]'
    REGISTER_BUTTON_INPUT = '//*[@id="customerForm"]/table/tbody/tr[13]/td[2]/input'
    CONFIRM_ERROR = "//span[@id='repeatedPassword.errors' or contains(@class,'error')]"

    def __init__(self, driver):
        super().__init__(driver)
        self._first_name_input = self._driver.find_element(By.XPATH, self.FIRST_NAME_INPUT)
        self._last_name_input = self._driver.find_element(By.XPATH, self.LAST_NAME_INPUT)
        self._address_input = self._driver.find_element(By.XPATH, self.ADDRESS_INPUT)
        self._city_input = self._driver.find_element(By.XPATH, self.CITY_INPUT)
        self._state_input = self._driver.find_element(By.XPATH, self.STATE_INPUT)
        self._zip_input = self._driver.find_element(By.XPATH, self.ZIP_INPUT)
        self._phone_input = self._driver.find_element(By.XPATH, self.PHONE_INPUT)
        self._ssn_input = self._driver.find_element(By.XPATH, self.SSN_INPUT)
        self._username_input = self._driver.find_element(By.XPATH, self.USERNAME_INPUT)
        self._password_input = self._driver.find_element(By.XPATH, self.PASSWORD_INPUT)
        self._confirm_password_input = self._driver.find_element(By.XPATH, self.CONFIRM_PASSWORD_INPUT)
        self._register_btn_input = self._driver.find_element(By.XPATH, self.REGISTER_BUTTON_INPUT)

    def fill_first_name(self, name):
        self._first_name_input.send_keys(name)

    def fill_last_name(self, last_name):
        self._last_name_input.send_keys(last_name)

    def fill_address(self, address):
        self._address_input.send_keys(address)

    def fill_city(self, city):
        self._city_input.send_keys(city)

    def fill_state(self, state):
        self._state_input.send_keys(state)

    def fill_zip(self, zip_code):
        self._zip_input.send_keys(zip_code)

    def fill_phone(self, phone):
        self._phone_input.send_keys(phone)

    def fill_ssn(self, ssn):
        self._ssn_input.send_keys(ssn)

    def fill_username(self, username):
        self._username_input.send_keys(username)

    def fill_password(self, password):
        self._password_input.send_keys(password)

    def fill_confirm_password(self, confirm_password):
        self._confirm_password_input.send_keys(confirm_password)

    def click_register_signup(self):
        self._register_btn_input.click()

    def get_error_confirm_text(self):
        return self._driver.find_element(By.XPATH, self.CONFIRM_ERROR).text

    def full_register_flow(self, firstname, lastname, address, city, state, zipcode, phone, ssn, username, password, confirm_password):
        self.fill_first_name(firstname)
        self.fill_last_name(lastname)
        self.fill_address(address)
        self.fill_city(city)
        self.fill_state(state)
        self.fill_zip(zipcode)
        self.fill_phone(phone)
        self.fill_ssn(ssn)
        self.fill_username(username)
        self.fill_password(password)
        self.fill_confirm_password(confirm_password)
        self.click_register_signup()