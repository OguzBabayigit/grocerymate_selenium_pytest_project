from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By

class BasePage:
    def __init__(self, driver, wait_seconds: int = 20):
        self.driver = driver
        self.wait = WebDriverWait(driver, wait_seconds)

    def visit(self, url):
        self.driver.get(url)

    def find(self, locator, timeout=None):
        try:
            wait = self.wait if timeout is None else WebDriverWait(self.driver, timeout)
            return wait.until(EC.element_to_be_clickable(locator))
        except TimeoutException:
            return None

    def click(self, locator):
        el = self.find(locator)
        if el is None:
            raise Exception(f"Element to click not found: {locator}")
        el.click()
        return el

    def type(self, locator, text):
        el = self.find(locator)
        if el is None:
            raise Exception(f"Element to type not found: {locator}")
        el.clear()
        el.send_keys(text)
        return el

    def is_element_present(self, locator, timeout=None):
        try:
            wait = self.wait if timeout is None else WebDriverWait(self.driver, timeout)
            return wait.until(EC.presence_of_element_located(locator))
        except TimeoutException:
            return None