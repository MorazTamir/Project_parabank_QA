from selenium.webdriver.common.by import By

from logic.main_page import MainPage

class LoginPage(MainPage):
    USER_NAME_INPUT = '//*[@name="username"]'
    PASSWORD_INPUT = '//*[@name="password"]'
    LOGIN_BUTTON = '//*[@id="loginPanel"]/form/div[3]/input'
    FORGOT_LOGIN_HREF = '//*[@id="loginPanel"]/p[1]/a'
    REGISTER_HREF = '//*[@id="loginPanel"]/p[2]/a'

    def __init__(self, driver):
        super().__init__(driver)
        self._user_name_input = self._driver.find_element(By.XPATH, self.USER_NAME_INPUT)
        self._password_input = self._driver.find_element(By.XPATH, self.PASSWORD_INPUT)
        self._login_button = self._driver.find_element(By.XPATH, self.LOGIN_BUTTON)
        self._forgot_login_href = self._driver.find_element(By.XPATH, self.FORGOT_LOGIN_HREF)
        self._register_login_href = self._driver.find_element(By.XPATH, self.REGISTER_HREF)

    def click_user_name(self):
        self._user_name_input.click()

    def click_password(self):
        self._password_input.click()

    def click_forgot_login(self):
        self._forgot_login_href.click()

    def click_register_login(self):
        self._register_login_href.click()

    def fill_user_input(self, email):
        self._user_name_input.clear()
        self._user_name_input.send_keys(email)

    def fill_password_user_input(self, password):
        self._password_input.clear()
        self._password_input.send_keys(password)

    def click_login_button(self):
        self._login_button.click()

    def full_login_flow(self, email, password):
        self.fill_user_input(email)
        self.fill_password_user_input(password)
        self.click_login_button()

    def user_field_is_empty(self):
        return self._user_name_input.is_empty()

    def password_field_is_empty(self):
        return self._password_input.is_empty()