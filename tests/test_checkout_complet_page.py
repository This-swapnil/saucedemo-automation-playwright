import allure
from allure_commons.types import AttachmentType
import pytest

from PageObjects.Checkout_Complete_Page import CheckoutCompletePage
from PageObjects.Checkout_Page import CheckoutPage
from PageObjects.Cart_Page import CartPage
from PageObjects.Checkout_Form_Page import CheckoutFormPage
from PageObjects.product_list_page import ProductListPage
from utilities.base_class import BaseClass


class TestCompleteCheckoutPage(BaseClass):

    @pytest.mark.order(1)
    def test_user_login(self, get_logger):
        log = get_logger
        log.info("Step 1: Perform complete login")
        self.perform_complete_login()
        log.info("Login Successful")

    @pytest.mark.order(2)
    def test_title(self, get_logger):
        log = get_logger
        log.info("==== Verify Complete title on checkout complete page. ====")

        checkout_form_page = CheckoutFormPage(self.page)
        plp = ProductListPage(self.page)
        cart_page = CartPage(self.page)
        checkout_page = CheckoutPage(self.page)
        checkout_complete_page = CheckoutCompletePage(self.page)

        log.info("Complete the orders by adding all the products")
        plp.add_all_products_to_cart()
        plp.click_cart_button()
        cart_page.click_checkout_button()
        checkout_form_page.enter_first_name("Rohit")
        checkout_form_page.enter_last_name("Sharma")
        checkout_form_page.enter_post_code("4545")
        checkout_form_page.click_continue_btn()
        checkout_page.click_on_finish_btn()

        log.info("Order is finished and success message is displayed")
        page_title = checkout_complete_page.get_title()
        try:
            assert "Complete!" in page_title
            log.info("'Checkout: Complete!' is displayed.")
            log.info("**** Test Title is Successful. ****")
        except Exception as e:
            log.info(f"'Checkout: Complete!' is not displayed. Error: {e}")
            allure.attach(
                self.page.screenshot(), "evidence", attachment_type=AttachmentType.PNG
            )
            pytest.fail("'Checkout: Complete!' is not displayed.")
            log.info("**** Test Title is Failed. ****")

    @pytest.mark.order(3)
    def test_successful_message(self, get_logger):
        log = get_logger
        log.info("==== Verify success message on  checkout complete page. ====")
        checkout_form_page = CheckoutFormPage(self.page)
        plp = ProductListPage(self.page)
        cart_page = CartPage(self.page)
        checkout_page = CheckoutPage(self.page)
        checkout_complete_page = CheckoutCompletePage(self.page)

        log.info("Complete the orders by adding all the products")
        plp.add_all_products_to_cart()
        plp.click_cart_button()
        cart_page.click_checkout_button()
        checkout_form_page.enter_first_name("Rohit")
        checkout_form_page.enter_last_name("Sharma")
        checkout_form_page.enter_post_code("4545")
        checkout_form_page.click_continue_btn()
        checkout_page.click_on_finish_btn()

        log.info("Order is finished and success message is displayed")
        success_msg = checkout_complete_page.get_success_msg()
        try:
            assert "Thank you" in success_msg
            log.info("Thank you message is displayed.")
            log.info("**** Test Successful Message is Successful. ****")
        except Exception as e:
            log.error(f"Thank you message is not displayed. Error: {e}")
            allure.attach(
                self.page.screenshot(), "evidence", attachment_type=AttachmentType.PNG
            )
            pytest.fail("Thank you message is not displayed.")
            log.info("**** Test Successful Message is Failed. ****")

    @pytest.mark.order(4)
    def test_back_button(self, get_logger):
        log = get_logger
        log.info("==== Verify Back Button on checkout completed page ====")

        checkout_form_page = CheckoutFormPage(self.page)
        plp = ProductListPage(self.page)
        cart_page = CartPage(self.page)
        checkout_page = CheckoutPage(self.page)
        checkout_complete_page = CheckoutCompletePage(self.page)

        log.info("Complete the orders by adding all the products")
        plp.add_all_products_to_cart()
        plp.click_cart_button()
        cart_page.click_checkout_button()
        checkout_form_page.enter_first_name("Rohit")
        checkout_form_page.enter_last_name("Sharma")
        checkout_form_page.enter_post_code("4545")
        checkout_form_page.click_continue_btn()
        checkout_page.click_on_finish_btn()

        log.info("Order is finished and success message is displayed")
        log.info("Now click on Back Button")
        checkout_complete_page.click_back_btn()
        log.info("Verify user is navigated to inventory page")
        try:
            assert "inventory" in self.page.url
            log.info("User is navigated to inventory page")
            log.info("**** Test Back Button Successful. ****")
        except Exception as e:
            log.error(f"User is not redirected to home/inventory page. Error: {e}")
            allure.attach(
                self.page.screenshot(), "evidence", attachment_type=AttachmentType.PNG
            )
            pytest.fail("User is not redirected to home/inventory page")
            log.info("**** Test Back Button Failed. ****")
