import logging
import re
from datetime import datetime
from pathlib import Path
import pytest
import allure
from selenium import webdriver
from dotenv import load_dotenv
from utils.logger_config import configure_logger
from selenium.webdriver.support.event_firing_webdriver import EventFiringWebDriver
from utils.selenium_listener import EventSeleniumListener

load_dotenv()
configure_logger()
logger = logging.getLogger(__name__)

SCREENSHOTS_DIR = Path(__file__).resolve().parent / "screenshots"
SCREENSHOTS_DIR.mkdir(exist_ok=True)

@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.implicitly_wait(20)
    driver.maximize_window()
    driver.get("https://demowebshop.tricentis.com/")

    yield EventFiringWebDriver(driver, EventSeleniumListener())

    driver.quit()

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    setattr(item, "report_" + report.when, report)

@pytest.fixture(autouse=True)
def save_screenshot(request, driver):
    yield

    setup_report = getattr(request.node, "report_setup", None)
    call_report = getattr(request.node, "report_call", None)

    failed = (setup_report and setup_report.failed) or (call_report and call_report.failed)

    if not failed:
        return

    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    safe_test_name = re.sub(r'[<>:"/\\|?*]', "_", request.node.name)
    filename = f"{safe_test_name}_{timestamp}.png"

    screenshot_path = SCREENSHOTS_DIR / filename
    logger.error("Test failed: %s", request.node.nodeid)

    if driver.save_screenshot(str(screenshot_path)):
        logger.info("Screenshot saved: %s", screenshot_path)

        allure.attach.file(
            str(screenshot_path),
            name="Screenshot on failure",
            attachment_type=allure.attachment_type.PNG
        )
    else:
        logger.error("Screenshot was not saved")





