from base_test import BaseTest
from pages.product_page import ProductPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
import logging

logger = logging.getLogger(__name__)
class TestCheckout(BaseTest):

    def test_successful_checkout(self):
        logger.info("Starting successful checkout test")
        product_page = ProductPage(self.driver)
        logger.debug("Opening product page")
        product_page.open_product_page()
        logger.debug("Adding product to cart")
        product_page.click_add_to_cart()

        assert product_page.get_cart_quantity() == "(1)", "Product was not added to cart"
        logger.info("Product successfully added to cart")

        cart_page = CartPage(self.driver)
        logger.debug("Opening shopping cart")
        cart_page.click_cart_link()
        logger.debug("Accepting terms and conditions")
        cart_page.accept_terms()
        logger.debug("Proceeding to checkout")
        cart_page.click_checkout()

        checkout_page = CheckoutPage(self.driver)
        logger.debug("Preparing billing address")
        checkout_page.prepare_billing_address("Test Test1, Street Test 1, Ashdod 3344556, Israel")
        logger.debug("Confirming billing address")
        checkout_page.click_billing_continue()

        logger.debug("Confirming shipping address")
        checkout_page.click_shipping_continue()
        logger.debug("Selecting ground shipping")
        checkout_page.select_ground_shipping()
        logger.debug("Confirming shipping method")
        checkout_page.click_shipping_method_continue()
        logger.debug("Selecting cash on delivery")
        checkout_page.select_cash_on_delivery()
        logger.debug("Confirming payment method")
        checkout_page.click_payment_method_continue()
        logger.debug("Confirming payment information")
        checkout_page.click_payment_info_continue()

        logger.debug("Checking product name in order")
        assert checkout_page.get_order_product_name() == "Computing and Internet", "Wrong product in order"
        logger.debug("Checking order total")
        assert checkout_page.get_order_total() == "17.00", "Incorrect order total"

        logger.debug("Confirming order")
        checkout_page.click_confirm_order()

        assert checkout_page.get_order_success_message() == "Your order has been successfully processed!", "Order was not completed successfully"
        logger.info("Checkout test completed successfully")