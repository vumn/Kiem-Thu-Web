from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from pages.base_page import BasePage


class KeyPressesPage(BasePage):
    """Page Object cho trang /key_presses (Tuần 6)."""

    PATH = "/key_presses"
    TARGET_INPUT = (By.ID, "target")
    RESULT_LABEL = (By.ID, "result")

    def open(self):
        super().open(self.PATH)
        self.wait_visible(self.TARGET_INPUT)
        return self

    def press_key(self, key):
        ActionChains(self.driver).send_keys(key).perform()
        WebDriverWait(self.driver, self.timeout).until(
            lambda d: d.find_element(*self.RESULT_LABEL).text.strip() != ""
        )
        return self

    def get_result_text(self) -> str:
        return self.get_text(self.RESULT_LABEL)

