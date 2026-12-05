import os
import pytest
from pages.login_page import LoginPage
import logging

logger = logging.getLogger(__name__)
class BaseTest:

    @pytest.fixture(autouse=True)
    def setup(self, driver, save_screenshot):
        logger.info("Starting test setup")
        self.driver = driver
        self.login_page = LoginPage(self.driver)
        self.email = os.getenv("TEST_EMAIL")
        self.password = os.getenv("TEST_PASSWORD")

        if not self.email or not self.password:
            logger.warning("Login credentials are missing")
            pytest.fail("Login credentials are missing")

        logger.debug("Opening login page")
        self.login_page.open_login_page()
        self.login_page.fill_email_field(self.email)
        self.login_page.fill_password_field(self.password)
        self.login_page.click_on_login_button()

        if not self.login_page.is_logout_displayed():
            logger.error("Login failed")
            pytest.fail("Login failed")

        logger.info("Login successful")