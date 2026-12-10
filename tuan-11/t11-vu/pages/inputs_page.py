from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from pages.base_page import BasePage


class InputsPage(BasePage):
    """Page Object cho trang /inputs (Tuần 6)."""

    PATH = "/inputs"
    NUMBER_INPUT = (By.CSS_SELECTOR, "input[type='number']")

    def open(self):
        return super().open(self.PATH)

    def enter_value(self, value: str):
        self.type(self.NUMBER_INPUT, value)
        return self

    def clear_value(self):
        self.wait_visible(self.NUMBER_INPUT).clear()
        return self

    def press_arrow_up(self, times: int = 1):
        element = self.wait_visible(self.NUMBER_INPUT)
        for _ in range(times):
            element.send_keys(Keys.ARROW_UP)
        return self

    def press_arrow_down(self, times: int = 1):
        element = self.wait_visible(self.NUMBER_INPUT)
        for _ in range(times):
            element.send_keys(Keys.ARROW_DOWN)
        return self

    def get_value(self) -> str:
        return self.wait_visible(self.NUMBER_INPUT).get_attribute("value")

