
import pytest
from selenium import webdriver
from dotenv import load_dotenv
from utils.logger_config import configure_logger

load_dotenv()
configure_logger()

@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.implicitly_wait(20)
    driver.maximize_window()
    driver.get("https://demowebshop.tricentis.com/")

    yield driver

    driver.quit()





