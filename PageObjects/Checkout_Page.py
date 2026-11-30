from PageObjects.base_page import BasePage
from decimal import Decimal


class CheckoutPage(BasePage):
    def __init__(self, page) -> None:
        super().__init__(page)

        # Locators
        self.item_total = page.locator(".summary_subtotal_label")
        self.tax = page.locator(".summary_tax_label")
        self.total = page.locator(".summary_total_label")
        self.item_price_locator = page.locator(".inventory_item_price")
        self.quantity_locator = page.locator(".cart_quantity")
        self.cancel_btn = page.locator("#cancel")
        self.finish_btn = page.locator("#finish")
        self.thankyou_msg = page.locator(".complete-header")  # Final Page
        self.receipt_section = page.locator(".summary_info")
        self.title_heading = page.locator(".title")

    # Get methods
    def get_item_total(self) -> Decimal:
        return Decimal(self.get_text(self.item_total).split("$")[1])

    def get_tax(self) -> Decimal:
        tax_text = self.get_text(self.tax)
        return Decimal(tax_text.split("$", 1)[1])

    def get_total(self) -> Decimal:
        return Decimal(self.get_text(self.total).split("$")[1])

    def get_thankyou_msg(self) -> str:
        return self.get_text(self.thankyou_msg)

    def get_price_of_all_items(self) -> list[Decimal]:
        return [
            Decimal(self.get_text(price)[1:]) for price in self.item_price_locator.all()
        ]

    def get_quantities(self) -> int:
        return sum(int(self.get_text(qty)) for qty in self.quantity_locator.all())

    # Click methods
    def click_on_cancel_btn(self) -> None:
        self.click(self.cancel_btn)

    def click_on_finish_btn(self) -> None:
        self.click(self.finish_btn)
        # checkout_complete_page = CheckoutCompletePage(self.page)
        # return checkout_complete_page

    # Complete Action mehtods
    def checkout_overview_heading_exists(self) -> bool:
        return "Overview" in self.get_text(self.title_heading)

    def calculate_item_total(self) -> Decimal:
        return sum(self.get_price_of_all_items(), Decimal("0.00"))

    def calculate_total(self) -> Decimal:
        return self.calculate_item_total() + self.get_tax()

    def capture_receipt(self, name: str) -> None:
        self.receipt_section.screenshot(path=name)

    # def navigate_to_checkout_complete_page(
    #     self, plp, cart_page, checkout_form_page, checkout_page
    # ):
    #     plp.click_cart_button()
    #     cart_page.click_checkout_button()
    #     checkout_form_page.click_continue_btn()
    #     checkout_form_page.enter_first_name("swapnil")
    #     checkout_form_page.enter_last_name("sonawane")
    #     checkout_form_page.enter_post_code("4455")
    #     checkout_form_page.click_continue_btn()
    #     checkout_complete_page = checkout_page.click_on_finish_button()
    #     return checkout_complete_page
