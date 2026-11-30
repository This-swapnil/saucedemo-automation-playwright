from decimal import Decimal
from tabnanny import check

import allure
from allure_commons.types import AttachmentType
import pytest

from PageObjects.Cart_Page import CartPage
from PageObjects.Checkout_Form_Page import CheckoutFormPage
from PageObjects.product_details_page import ProductDetailsPage
from PageObjects.product_list_page import ProductListPage
from utilities.base_class import BaseClass


class TestCheckoutOverviewPage(BaseClass):
    @pytest.mark.order(1)
    def test_user_login(self, get_logger):
        log = get_logger
        log.info("Step 1: Perform complete login")
        self.perform_complete_login()
        log.info("Login Successful")

    @pytest.mark.order(2)
    def test_checkout_all_items(self, get_logger):
        """
        This test will validate by checking out with all the present items and checking:
        Order total
        Item total
        Tax
        Quantities
        """
        log = get_logger
        log.info(
            "==== Verify products, item total, toal on checkout overview page and Thank You message after submitting the order for purchasing all the products. ===="
        )
        checkout_form_page = CheckoutFormPage(self.page)
        plp = ProductListPage(self.page)
        cart_page = CartPage(self.page)
        log.info("Step2: Add all the products to cart")
        plp.empty_cart()
        plp.add_all_products_to_cart()
        log.info("Step3: Navigate to checkout overview page")
        checkout_overview_page = checkout_form_page.navigate_to_checkout_overview_page(
            plp, cart_page, checkout_form_page
        )
        log.info("Capture receipt")
        checkout_overview_page.capture_receipt("reports/receipt_all_items.png")
        log.info("Verify item total, total and products on checkout overview page")
        try:
            assert (
                plp.get_number_of_cart_item() == checkout_overview_page.get_quantities()
            )
            log.info(
                "The number of products on cart page and on checkout overview page are same"
            )
            assert (
                checkout_overview_page.calculate_item_total()
                == checkout_overview_page.get_item_total()
            )
            log.info("The item total is calculated correctly")
            assert (
                checkout_overview_page.get_total()
                == checkout_overview_page.calculate_total()
            )
            log.info("The total amount is also calculated correctly")
            log.info("Click on Finish Button")
            checkout_overview_page.click_on_finish_btn()  ###########
        except AssertionError as e:
            log.error(
                "There is unexpected item totoal, total or products mentioned on checkout overview page"
            )
            log.error(f"Error: {e}")
            allure.attach(
                self.page.screenshot(), "evidence", attachment_type=AttachmentType.PNG
            )
            pytest.fail(
                "There is unexpected item totoal, total or products mentioned on checkout overview page"
            )
            log.info("**** Test Checkout All Items Failed. ****")
        try:
            assert "Thank you" in checkout_overview_page.get_thankyou_msg()
            log.info("Thank you message is dispalyed")
            log.info("**** Test Checkout All Items Successful. ****")
        except AssertionError as e:
            log.error("Thank you message is not dispalyed.")
            log.error(f"Error: {e}")
            allure.attach(
                self.page.screenshot(full_page=True),
                "evidence",
                attachment_type=AttachmentType.PNG,
            )
            pytest.fail("Thank you message is not dispalyed.")
            log.info("**** Test Checkout All Items Failed. ****")

    @pytest.mark.order(3)
    def test_checkout_one_item(self, get_logger):
        """
        This test will validate by checking out with single item either by name or price and checking:
        Order total
        Item total
        Tax
        Quantities
        """
        log = get_logger
        log.info(
            "Verify products, item total, total on checkout overview page and Thank you message after submitting the order for purchasing a single products."
        )
        checkout_form_page = CheckoutFormPage(self.page)
        plp = ProductListPage(self.page)
        cart_page = CartPage(self.page)
        price = "$15.99"
        log.info(f"Add the product to cart with price: {price}")
        plp.empty_cart()
        plp.add_to_cart_product_by_price(price=price)
        log.info("Step3: Navigate to checkout overview page")
        checkout_overview_page = checkout_form_page.navigate_to_checkout_overview_page(
            plp, cart_page, checkout_form_page
        )
        log.info("Capture the receipt")
        checkout_overview_page.capture_receipt("reports/receipt_single_items.png")
        try:
            assert (
                plp.get_number_of_cart_item() == checkout_overview_page.get_quantities()
            )
            log.info(
                f"The number of products on cart page: {plp.get_number_of_cart_item()} and on chekout overview page: {checkout_overview_page.get_quantities()} are same"
            )
            assert (
                checkout_overview_page.calculate_item_total()
                == checkout_overview_page.get_item_total()
            )
            log.info("The item total is calculated correctly")
            assert (
                checkout_overview_page.get_total()
                == checkout_overview_page.calculate_total()
            )
            log.info("The total amount is also calculated correctly")
            log.info("CLick on Finish button")
            checkout_overview_page.click_on_finish_btn()
        except AssertionError as e:
            log.error(
                "There is unexpected item totoal, total or products mentioned on checkout overview page"
            )
            log.error(f"Error: {e}")
            allure.attach(
                self.page.screenshot(), "evidence", attachment_type=AttachmentType.PNG
            )
            pytest.fail(
                "There is unexpected item totoal, total or products mentioned on checkout overview page"
            )
            log.info("**** Test Checkout Single Item Failed. ****")
        try:
            assert "Thank you" in checkout_overview_page.get_thankyou_msg()
            log.info("Thank you message is dispalyed")
            log.info("**** Test Checkout Single Item Successful. ****")
        except AssertionError as e:
            log.error("Thank you message is not dispalyed.")
            log.error(f"Error: {e}")
            allure.attach(
                self.page.screenshot(full_page=True),
                "evidence",
                attachment_type=AttachmentType.PNG,
            )
            pytest.fail("Thank you message is not dispalyed.")
            log.info("**** Test Checkout Single Item Failed. ****")

    @pytest.mark.order(4)
    def test_cancel_button(self, get_logger):
        """
        This test will check the functionality of cancel button.
        """
        log = get_logger
        log.info("==== Verify cancel button on checkout overview page. ====")
        checkout_form_page = CheckoutFormPage(self.page)
        plp = ProductListPage(self.page)
        cart_page = CartPage(self.page)
        price = "$15.99"
        log.info(f"Add the product to cart with price: {price}")
        plp.empty_cart()
        plp.add_to_cart_product_by_price(price=price)
        log.info("Step3: Navigate to checkout overview page")
        checkout_overview_page = checkout_form_page.navigate_to_checkout_overview_page(
            plp, cart_page, checkout_form_page
        )
        log.info("Click on cancel button")
        checkout_overview_page.click_on_cancel_btn()
        log.info(
            'Verify user is navigated back to the home page with "Products" heading'
        )
        try:
            assert "Products" in plp.get_page_heading()
            log.info("User is redirected to home page and products head is dispalyed")
            log.info("**** Test Cancel Button Successful. ****")
        except AssertionError as e:
            log.error(f"User is not redirected to home page. Error: {e}")
            allure.attach(
                self.page.screenshot(full_page=True),
                "evidence",
                attachment_type=AttachmentType.PNG,
            )
            pytest.fail("Thank you message is not dispalyed.")
            log.info("**** Test Cancel Button Failed. ****")

    @pytest.mark.order(5)
    def test_checkout_with_zero_total(self, get_logger):
        """
        Verify user is not able to proceed if cart is empty.
        """
        log = get_logger
        log.info("==== Verify cancel button on checkout overview page. ====")
        checkout_form_page = CheckoutFormPage(self.page)
        plp = ProductListPage(self.page)
        cart_page = CartPage(self.page)
        pdp = ProductDetailsPage(self.page)
        log.info("Step2: Add product to cart")
        pdp.add_random_product_to_cart()
        pdp.click_remove_button()
        pdp.click_cart_button()
        cart_page.click_checkout_button()
        checkout_overview_page = checkout_form_page.navigate_to_checkout_overview_page(
            plp, cart_page, checkout_form_page
        )
        log.info("Capture the receipt")
        checkout_overview_page.capture_receipt("reports/receipt_zero_items.png")
        try:
            assert checkout_overview_page.get_total() == Decimal(0.0)
            checkout_overview_page.click_on_finish_btn()
            assert checkout_overview_page.checkout_overview_heading_exists()
            log.info("User is unable to proceed with having order total as 0.0")
            log.info("**** Test Checkout with 0.0 Total Button Successful. ****")
        except AssertionError as e:
            log.error(
                f"User is able to proceed with having order total as 0.0. Error: {e}"
            )
            allure.attach(
                self.page.screenshot(full_page=True),
                "evidence",
                attachment_type=AttachmentType.PNG,
            )
            pytest.fail("User is able to proceed with having order total as 0.0.")
            log.info("**** Test Checkout with 0.0 Total Button Failed. ****")
