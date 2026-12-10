from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class DynamicLoadingPage(BasePage):
    """Page Object cho trang /dynamic_loading/1 và /dynamic_loading/2 (Tuần 7)."""

    START_BUTTON = (By.CSS_SELECTOR, "#start button")
    FINISH_TEXT = (By.CSS_SELECTOR, "#finish h4")

    def open_example(self, example_num: int):
        return super().open(f"/dynamic_loading/{example_num}")

    def click_start(self):
        self.click(self.START_BUTTON)
        return self

    def wait_for_finish_text(self, timeout: int | None = None) -> str:
        return self.get_text(self.FINISH_TEXT, timeout=timeout)

