
from pages.login_page import LoginPage
import os
import logging
import allure

logger = logging.getLogger(__name__)
class TestLogin:

    @allure.title("Successful login")
    @allure.description("Verify login with valid email and password")
    @allure.feature("Login")
    @allure.story("Positive login")

    def test_successful_login(self, driver):
        logger.info("Starting successful login test")
        login_page = LoginPage(driver)

        with allure.step("Open login page"):
            login_page.open_login_page()

        with allure.step("Enter valid email"):
            login_page.fill_email_field(os.getenv("TEST_EMAIL"))

        with allure.step("Enter valid password"):
            login_page.fill_password_field(os.getenv("TEST_PASSWORD"))

        with allure.step("Click login button"):
            login_page.click_on_login_button()

        with allure.step("Verify successful login"):
            assert login_page.is_logout_displayed()

        logger.info("Login test completed successfully")

    @allure.title("Login with incorrect password")
    @allure.description("Verify that login fails with an incorrect password")
    @allure.feature("Login")
    @allure.story("Negative login")

    def test_login_with_wrong_password(self, driver):
        logger.info("Starting login test with incorrect password")
        login_page = LoginPage(driver)

        with allure.step("Open login page"):
            login_page.open_login_page()

        with allure.step("Enter valid email"):
            login_page.fill_email_field(os.getenv("TEST_EMAIL"))

        with allure.step("Enter incorrect password"):
            login_page.fill_password_field(os.getenv("INVALID_PASSWORD"))

        with allure.step("Click login button"):
            login_page.click_on_login_button()

        with allure.step("Verify incorrect credentials error"):
            assert "The credentials provided are incorrect" in login_page.get_error_message()

        logger.info("Incorrect password test completed successfully")

    @allure.title("Login with empty password")
    @allure.description("Verify that login fails with an empty password")
    @allure.feature("Login")
    @allure.story("Negative login")

    def test_login_with_empty_password(self, driver):
        logger.info("Starting login test with empty password")
        login_page = LoginPage(driver)

        with allure.step("Open login page"):
            login_page.open_login_page()

        with allure.step("Enter valid email"):
            login_page.fill_email_field(os.getenv("TEST_EMAIL"))

        with allure.step("Leave password field empty"):
            login_page.fill_password_field("")

        with allure.step("Click login button"):
            login_page.click_on_login_button()

        with allure.step("Verify incorrect credentials error"):
            assert "The credentials provided are incorrect" in login_page.get_error_message()

        logger.info("Empty password test completed successfully")

    @allure.title("Login with invalid email")
    @allure.description("Verify that login fails with an invalid email address")
    @allure.feature("Login")
    @allure.story("Negative login")

    def test_login_with_invalid_email(self, driver):
        logger.info("Starting login test with invalid email")
        login_page = LoginPage(driver)

        with allure.step("Open login page"):
            login_page.open_login_page()

        with allure.step("Enter invalid email"):
            login_page.fill_email_field(os.getenv("INVALID_EMAIL"))

        with allure.step("Enter valid password"):
            login_page.fill_password_field(os.getenv("TEST_PASSWORD"))

        with allure.step("Click login button"):
            login_page.click_on_login_button()

        with allure.step("Verify invalid email error"):
            assert "Please enter a valid email address." in login_page.get_invalid_email_error()

        logger.info("Invalid email test completed successfully")








