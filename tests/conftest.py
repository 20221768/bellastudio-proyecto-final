import pytest
from pathlib import Path
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait

BASE_URL = "http://127.0.0.1:8000/index.html"
EVIDENCE = Path(__file__).resolve().parents[1] / "evidencias"

@pytest.fixture
def driver():
    options = Options()
    options.add_argument("--window-size=1440,1000")
    options.add_argument("--disable-notifications")
   # options.add_argument("--headless=new")  # descomentar para modo sin interfaz
    browser = webdriver.Chrome(options=options)
    browser.get(BASE_URL)
    browser.execute_script("localStorage.clear(); sessionStorage.clear();")
    browser.refresh()
    browser.wait = WebDriverWait(browser, 10)
    yield browser
    browser.quit()

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.when == "call":
        browser = item.funcargs.get("driver")
        if browser:
            EVIDENCE.mkdir(parents=True, exist_ok=True)
            suffix = "PASSED" if report.passed else "FAILED"
            browser.save_screenshot(str(EVIDENCE / f"{item.name}_{suffix}.png"))