
from pages.login_page import LoginPage
import os
import logging

logger = logging.getLogger(__name__)
class TestLogin:

    def test_successful_login(self, driver):
        logger.info("Starting successful login test")
        login_page = LoginPage(driver)
        login_page.open_login_page()
        login_page.fill_email_field(os.getenv("TEST_EMAIL"))
        login_page.fill_password_field(os.getenv("TEST_PASSWORD"))
        login_page.click_on_login_button()

        assert login_page.is_logout_displayed()
        logger.info("Login test completed successfully")

    def test_login_with_wrong_password(self, driver):
        logger.info("Starting login test with incorrect password")
        login_page = LoginPage(driver)
        login_page.open_login_page()
        login_page.fill_email_field(os.getenv("TEST_EMAIL"))
        login_page.fill_password_field(os.getenv("INVALID_PASSWORD"))
        login_page.click_on_login_button()

        assert "The credentials provided are incorrect" in login_page.get_error_message()
        logger.info("Incorrect password test completed successfully")

    def test_login_with_empty_password(self, driver):
        logger.info("Starting login test with empty password")
        login_page = LoginPage(driver)
        login_page.open_login_page()
        login_page.fill_email_field(os.getenv("TEST_EMAIL"))
        login_page.fill_password_field("")
        login_page.click_on_login_button()

        assert "The credentials provided are incorrect" in login_page.get_error_message()
        logger.info("Empty password test completed successfully")

    def test_login_with_invalid_email(self, driver):
        logger.info("Starting login test with invalid email")
        login_page = LoginPage(driver)
        login_page.open_login_page()
        login_page.fill_email_field(os.getenv("INVALID_EMAIL"))
        login_page.fill_password_field(os.getenv("TEST_PASSWORD"))
        login_page.click_on_login_button()

        assert "Please enter a valid email address." in login_page.get_invalid_email_error()
        logger.info("Invalid email test completed successfully")








