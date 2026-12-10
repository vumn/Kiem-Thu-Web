from locators import InputsPageLocators, KeyPressesPageLocators
from pages.base_page import BasePage


class InputsPage(BasePage):
    """Page Object cho trang /inputs (Tuần 6 - W1)."""

    PATH = "/inputs"

    def load(self):
        return self.open(self.PATH)

    def send_keys_to_input(self, value):
        element = self.wait_visible(InputsPageLocators.NUMBER_INPUT)
        element.send_keys(value)

    def clear_input(self):
        self.wait_visible(InputsPageLocators.NUMBER_INPUT).clear()

    def get_value(self) -> str:
        return self.wait_visible(InputsPageLocators.NUMBER_INPUT).get_attribute("value")


class KeyPressesPage(BasePage):
    """Page Object cho trang /key_presses (Tuần 6 - W1)."""

    PATH = "/key_presses"

    def load(self):
        return self.open(self.PATH)

    def press_key(self, key):
        target = self.wait_visible(KeyPressesPageLocators.TARGET_INPUT)
        target.click()
        target.send_keys(key)

    def get_result_text(self) -> str:
        return self.wait_visible(KeyPressesPageLocators.RESULT_TEXT).text
