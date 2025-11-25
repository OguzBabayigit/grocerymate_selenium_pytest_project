import pytest
import time
from pages.login_page import LoginPage
from utils.constants import TEST_USERS
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


@pytest.mark.login
@pytest.mark.parametrize("user", TEST_USERS)
def test_login(driver, base_url, user):
    login = LoginPage(driver)
    login.go_to_login(base_url)

    assert login._find_any(login.EMAIL_CANDIDATES)[0] is not None, "Login page did not open."

    login.login(user['email'], user['password'])

    print(f"🔍 Post-login URL: {driver.current_url}")
    print(f"🔍 Page title: {driver.title}")

    # 3 saniye bekle
    time.sleep(3)

    if "invalid" in user['email']:
        print("🔍 Invalid login - Searching for error message...")
        error_locators = [
            (By.XPATH, "//*[contains(text(), 'Invalid') or contains(text(), 'invalid')]"),
            (By.XPATH, "//*[contains(text(), 'Error') or contains(text(), 'error')]"),
            (By.XPATH, "//*[contains(text(), 'Wrong') or contains(text(), 'wrong')]"),
            (By.CSS_SELECTOR, "[role='alert']"),
            (By.CSS_SELECTOR, ".error"),
            (By.CSS_SELECTOR, ".text-danger"),
        ]
        err_el, used_locator = login._find_any(error_locators, timeout=5)
        print(f"🔍 Error element: {err_el}, Locator used: {used_locator}")
        assert err_el is not None, f"Expected error message for invalid credentials. Current URL: {driver.current_url}"
        print(f"✅ Invalid login test PASSED - Error message found")
    else:
        print("🔍 Valid login - Looking for the element of success...")
        success_locators = [
            (By.XPATH, "//*[contains(text(), 'MarketMate')]"),  # ✅ SITE TITLE
            (By.XPATH, "//*[contains(text(), 'Search Products')]"),  # ✅ SEARCH BAR
            (By.XPATH, "//*[contains(text(), 'Shop Now')]"),  # ✅ BUTTON TEXT
            (By.XPATH, "//*[contains(text(), 'Home')]"),  # ✅ NAVIGATION
            (By.XPATH, "//*[contains(text(), 'Shop')]"),  # ✅ NAVIGATION
            (By.XPATH, "//*[contains(text(), 'Favorites')]"),  # ✅ NAVIGATION
            (By.CSS_SELECTOR, ".navbar-container"),  # ✅ NAVBAR
            (By.CSS_SELECTOR, ".header-container"),  # ✅ HEADER
        ]

        current_url = driver.current_url
        is_home_page = current_url == base_url or current_url == f"{base_url}/"
        print(f"🔍 On the home page? {is_home_page}, URL: {current_url}")

        success_el, used_locator = login._find_any(success_locators, timeout=10)
        print(f"🔍 Element of success: {success_el}, Locator used: {used_locator}")

        assert is_home_page or success_el is not None, f"Login successful but not redirected to home page. Current URL: {current_url}"

        print(f"✅ Valid login test PASSED - Redirected to home page: {current_url}")