from locators import DynamicLoadingPageLocators
from pages.base_page import BasePage


class DynamicLoadingPage(BasePage):
    """Page Object cho /dynamic_loading/1 và /dynamic_loading/2 (Tuần 7 - W1)."""

    def load_example(self, example_number: int):
        return self.open(f"/dynamic_loading/{example_number}")

    def click_start(self):
        self.click(DynamicLoadingPageLocators.START_BUTTON)

    def wait_finish_text(self, use_header: bool = False, timeout: int | None = None) -> str:
        locator = (
            DynamicLoadingPageLocators.FINISH_HEADER
            if use_header
            else DynamicLoadingPageLocators.FINISH_DIV
        )
        return self.wait_visible(locator, timeout=timeout).text
