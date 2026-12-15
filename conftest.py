import pytest
import allure
import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from api_wrapper import ApiClient


@pytest.fixture(scope="function")
def browser():
    options = webdriver.ChromeOptions()
    options.add_argument("--headless")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-gpu")
    options.add_argument("--window-size=1920,1080")

    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
    driver.implicitly_wait(15)  # Увеличили ожидание до 15 секунд
    yield driver
    driver.quit()


# Фикстура для задержки API-тестов (чтобы не ловить 429)
@pytest.fixture(autouse=True)
def slow_down_tests(request):
    if "test_api" in request.node.nodeid:
        time.sleep(1)


# Хук для скриншотов при падении UI-тестов
@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        if "browser" in item.fixturenames:
            browser = item.funcargs["browser"]
            try:
                screenshot = browser.get_screenshot_as_png()
                allure.attach(screenshot, name="screenshot", attachment_type=allure.attachment_type.PNG)
            except Exception:
                pass

@pytest.fixture(scope="session")
def api_client():
    return ApiClient("https://jsonplaceholder.typicode.com")

def pytest_configure(config):
    config.addinivalue_line(
        "markers", "no_rerun: mark test to skip rerun on failure"
    )

def pytest_runtest_protocol(item, nextitem):
    # Если у теста есть маркер no_rerun — отключаем rerun для него
    if "no_rerun" in item.keywords:
        # Принудительно запускаем один раз без повторов
        item.config.option.reruns = 0
    return None