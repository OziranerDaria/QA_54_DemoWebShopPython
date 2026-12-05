from base_test import BaseTest
from pages.product_page import ProductPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
import logging
import allure

logger = logging.getLogger(__name__)
class TestCheckout(BaseTest):

    @allure.title("Successful purchase")
    @allure.description("Verify successful purchase of a product")
    @allure.feature("Checkout")
    @allure.story("Purchase")

    def test_successful_checkout(self):
        logger.info("Starting successful checkout test")
        product_page = ProductPage(self.driver)

        with allure.step("Open product page"):
            logger.debug("Opening product page")
            product_page.open_product_page()

        with allure.step("Add product to cart"):
            logger.debug("Adding product to cart")
            product_page.click_add_to_cart()

        with allure.step("Verify cart quantity"):
            assert product_page.get_cart_quantity() == "(1)", "Product was not added to cart"
            logger.info("Product successfully added to cart")

        cart_page = CartPage(self.driver)

        with allure.step("Open shopping cart"):
            logger.debug("Opening shopping cart")
            cart_page.click_cart_link()

        with allure.step("Accept terms and conditions"):
            logger.debug("Accepting terms and conditions")
            cart_page.accept_terms()

        with allure.step("Proceed to checkout"):
            logger.debug("Proceeding to checkout")
            cart_page.click_checkout()

        checkout_page = CheckoutPage(self.driver)

        with allure.step("Confirm billing address"):
            logger.debug("Preparing billing address")
            checkout_page.prepare_billing_address("Test Test1, Street Test 1, Ashdod 3344556, Israel")
            logger.debug("Confirming billing address")
            checkout_page.click_billing_continue()

        with allure.step("Confirm shipping address"):
            logger.debug("Confirming shipping address")
            checkout_page.click_shipping_continue()

        with allure.step("Select shipping method"):
            logger.debug("Selecting ground shipping")
            checkout_page.select_ground_shipping()
            logger.debug("Confirming shipping method")
            checkout_page.click_shipping_method_continue()

        with allure.step("Select payment method"):
            logger.debug("Selecting cash on delivery")
            checkout_page.select_cash_on_delivery()
            logger.debug("Confirming payment method")
            checkout_page.click_payment_method_continue()

        with allure.step("Confirm payment information"):
            logger.debug("Confirming payment information")
            checkout_page.click_payment_info_continue()

        with allure.step("Verify order details"):
            logger.debug("Checking product name in order")
            assert checkout_page.get_order_product_name() == "Computing and Internet", "Wrong product in order"
            logger.debug("Checking order total")
            assert checkout_page.get_order_total() == "17.00", "Incorrect order total"

        with allure.step("Confirm order"):
            logger.debug("Confirming order")
            checkout_page.click_confirm_order()

        with allure.step("Verify successful purchase"):
            assert checkout_page.get_order_success_message() == "Your order has been successfully processed!", "Order was not completed successfully"

        logger.info("Checkout test completed successfully")