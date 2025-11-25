from selenium.webdriver.common.by import By
from .base_page import BasePage


class LoginPage(BasePage):
    EMAIL_CANDIDATES = [
        (By.CSS_SELECTOR, "input[type='email']"),
        (By.CSS_SELECTOR, "input.form-input[type='email']"),
        (By.CSS_SELECTOR, ".form-input[type='email']"),
    ]
    PASSWORD_CANDIDATES = [
        (By.CSS_SELECTOR, "input[type='password']"),
        (By.CSS_SELECTOR, "input.form-input[type='password']"),
        (By.CSS_SELECTOR, ".form-input[type='password']"),
    ]
    LOGIN_BTN_CANDIDATES = [
        (By.CSS_SELECTOR, "button.submit-btn"),
        (By.XPATH, "//button[contains(text(), 'Sign In')]"),
        (By.CSS_SELECTOR, "button[type='submit']"),
    ]

    def go_to_login(self, base_url):
        self.visit(f"{base_url}/auth")

    def _find_any(self, candidates, timeout=10):
        for loc in candidates:
            el = self.is_element_present(loc, timeout=3)
            if el:
                print(f"✅ Element found with locator: {loc}")
                return el, loc
        print(f"❌ No element found with any candidate locator")
        return None, None

    def login(self, email, password):
        print(f"🔐 Attempting login with email: {email}")

        email_el, email_loc = self._find_any(self.EMAIL_CANDIDATES)
        if not email_el:
            available_inputs = self.driver.find_elements(By.TAG_NAME, "input")
            print(f"🔍 Available inputs on page: {len(available_inputs)}")
            for inp in available_inputs:
                print(f"   - type: {inp.get_attribute('type')}, class: {inp.get_attribute('class')}")
            raise Exception("Email input not found with any candidate locator")

        email_el.clear()
        email_el.send_keys(email)
        print("✅ Email entered")

        pwd_el, pwd_loc = self._find_any(self.PASSWORD_CANDIDATES)
        if not pwd_el:
            raise Exception("Password input not found with any candidate locator")

        pwd_el.clear()
        pwd_el.send_keys(password)
        print("✅ Password entered")

        btn_el, btn_loc = self._find_any(self.LOGIN_BTN_CANDIDATES)
        if not btn_el:
            raise Exception("Login button not found with any candidate locator")

        btn_el.click()
        print("✅ Login button clicked")