import logging
import allure

from pages.registration_page import RegistrationPage
import uuid

logger = logging.getLogger(__name__)
class TestRegistration:
    @allure.title("Successful registration")
    @allure.description("Verify registration with valid user data")
    @allure.feature("Registration")
    @allure.story("Positive registration")

    def test_successful_registration(self, driver):
        logger.info("Starting successful registration test")
        registration_page = RegistrationPage(driver)

        with allure.step("Open registration page"):
            registration_page.open_registration_page()

        with allure.step("Enter first name"):
            registration_page.fill_first_name_field("Test")

        with allure.step("Enter last name"):
            registration_page.fill_last_name_field("Test1")

        with allure.step("Enter unique email"):
            email = f"test.qa.{uuid.uuid4().hex[:8]}@example.com"
            registration_page.fill_email_field(email)

        with allure.step("Enter password"):
            registration_page.fill_password_field("Test123!")

        with allure.step("Confirm password"):
            registration_page.fill_confirm_password_field("Test123!")

        with allure.step("Click register button"):
            registration_page.click_on_register_button()

        with allure.step("Verify successful registration"):
            assert registration_page.get_success_message() == "Your registration completed"

        logger.info("Registration test completed successfully")

    @allure.title("Registration with empty first name")
    @allure.description("Verify that registration fails when first name is empty")
    @allure.feature("Registration")
    @allure.story("Negative registration")

    def test_registration_with_empty_first_name(self, driver):
        logger.info("Starting registration test with empty first name")
        registration_page = RegistrationPage(driver)

        with allure.step("Open registration page"):
            registration_page.open_registration_page()

        with allure.step("Enter last name"):
            registration_page.fill_last_name_field("Test1")

        with allure.step("Enter email"):
            registration_page.fill_email_field("negative.qa.1401@example.com")

        with allure.step("Enter password"):
            registration_page.fill_password_field("Test123!")

        with allure.step("Confirm password"):
            registration_page.fill_confirm_password_field("Test123!")

        with allure.step("Click register button"):
            registration_page.click_on_register_button()

        with allure.step("Verify first name error"):
            assert registration_page.get_first_name_error() == "First name is required."

        logger.info("Empty first name test completed successfully")

    @allure.title("Registration with empty last name")
    @allure.description("Verify that registration fails when last name is empty")
    @allure.feature("Registration")
    @allure.story("Negative registration")

    def test_registration_with_empty_last_name(self, driver):
        logger.info("Starting registration test with empty last name")
        registration_page = RegistrationPage(driver)

        with allure.step("Open registration page"):
            registration_page.open_registration_page()

        with allure.step("Enter first name"):
            registration_page.fill_first_name_field("Test")

        with allure.step("Enter email"):
            registration_page.fill_email_field("negative.qa.1402@example.com")

        with allure.step("Enter password"):
            registration_page.fill_password_field("Test123!")

        with allure.step("Confirm password"):
            registration_page.fill_confirm_password_field("Test123!")

        with allure.step("Click register button"):
            registration_page.click_on_register_button()

        with allure.step("Verify last name error"):
            assert registration_page.get_last_name_error() == "Last name is required."

        logger.info("Empty last name test completed successfully")

    @allure.title("Registration with mismatched passwords")
    @allure.description("Verify that registration fails when passwords do not match")
    @allure.feature("Registration")
    @allure.story("Negative registration")

    def test_registration_with_different_passwords(self, driver):
        logger.info("Starting registration test with mismatched passwords")
        registration_page = RegistrationPage(driver)

        with allure.step("Open registration page"):
            registration_page.open_registration_page()

        with allure.step("Enter first name"):
            registration_page.fill_first_name_field("Test")

        with allure.step("Enter last name"):
            registration_page.fill_last_name_field("Test1")

        with allure.step("Enter email"):
            registration_page.fill_email_field("negative.qa.1403@example.com")

        with allure.step("Enter password"):
            registration_page.fill_password_field("Test123!")

        with allure.step("Enter different confirmation password"):
            registration_page.fill_confirm_password_field("Test456!")

        with allure.step("Click register button"):
            registration_page.click_on_register_button()

        with allure.step("Verify password mismatch error"):
            assert registration_page.get_confirm_password_error() == "The password and confirmation password do not match."

        logger.info("Mismatched passwords test completed successfully")