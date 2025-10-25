
class BasePage:
    def __init__(self, driver, timeout=10):
        self._driver = driver
        self._timeout = timeout

    def get_url(self):
        return self._driver.current_url
