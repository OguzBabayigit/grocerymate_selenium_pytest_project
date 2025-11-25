import os
import pytest
from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from utils.helpers import screenshot_path
from pathlib import Path

ROOT = Path(__file__).parent.parent
REPORTS = ROOT / "reports"
SCREENSHOTS = ROOT / "screenshots"
REPORTS.mkdir(exist_ok=True)
SCREENSHOTS.mkdir(exist_ok=True)

@pytest.fixture(scope="session")
def base_url():
    from utils.constants import BASE_URL
    return BASE_URL

@pytest.fixture
def driver(request):
    chrome_options = Options()
    chrome_options.add_argument("--start-maximized")
    # Uncomment headless for CI environments:
    # chrome_options.add_argument("--headless=new")
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=chrome_options)

    yield driver

    # Teardown: capture screenshot on failure
    for item in request.session.items:
        # skip: this heuristic avoids heavy per-test introspection; screenshot handled in hook below
        pass
    driver.quit()

# PyTest hook to take screenshot on failure
def pytest_runtest_makereport(item, call):
    if call.when == "call":
        outcome = call.excinfo
        if outcome is not None:
            driver = item.funcargs.get("driver")
            if driver:
                path = screenshot_path(str(SCREENSHOTS), name=item.name)
                try:
                    driver.save_screenshot(path)
                    print(f"Screenshot saved to: {path}")
                except Exception as e:
                    print(f"Failed to take screenshot: {e}")
