from PageObjects.base_page import BasePage


class CheckoutCompletePage(BasePage):
    def __init__(self, page) -> None:
        super().__init__(page)

        # Locators
        self.title_text = page.locator(".title")
        self.messge = page.locator(".complete-header")  # Thank you msg
        self.back_button = page.locator("#back-to-products")

    def get_title(self) -> str:
        return self.get_text(self.title_text)

    def get_success_msg(self) -> str:
        return self.get_text(self.messge)

    def click_back_btn(self) -> None:
        self.click(self.back_button)
