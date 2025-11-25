import pytest
from pages.login_page import LoginPage

def test_placeholder_registration(driver, base_url):
    login = LoginPage(driver)
    login.go_to_login(base_url)
    assert "auth" in driver.current_url
    assert driver.current_url == "https://grocerymate.masterschool.com/auth"
