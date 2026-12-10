from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class HomePage(BasePage):
    """Page Object cho trang chủ (Tuần 4 - Smoke test)."""

    PATH = "/"
    HEADING = (By.CSS_SELECTOR, "h1.heading")

    def open(self):
        return super().open(self.PATH)

    def get_heading_text(self) -> str:
        return self.get_text(self.HEADING)

