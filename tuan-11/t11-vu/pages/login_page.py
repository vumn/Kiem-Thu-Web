from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class LoginPage(BasePage):
    """Page Object cho trang /login và trạng thái sau đăng nhập /secure (Tuần 5)."""

    PATH = "/login"
    SECURE_URL = f"{BasePage.BASE_URL}/secure"

    USERNAME_INPUT = (By.ID, "username")
    PASSWORD_INPUT = (By.ID, "password")
    SUBMIT_BUTTON = (By.CSS_SELECTOR, "button.radius")
    FLASH_BANNER = (By.ID, "flash")
    LOGOUT_BUTTON = (By.CSS_SELECTOR, "a.button.secondary.radius")

    def open(self):
        return super().open(self.PATH)

    def login(self, username: str, password: str):
        self.type(self.USERNAME_INPUT, username)
        self.type(self.PASSWORD_INPUT, password)
        self.click(self.SUBMIT_BUTTON)
        return self

    def get_flash_message(self) -> str:
        return self.get_text(self.FLASH_BANNER)

    def is_flash_displayed(self) -> bool:
        return self.wait_visible(self.FLASH_BANNER).is_displayed()

    def wait_for_secure_page(self) -> bool:
        return self.wait_url_to_be(self.SECURE_URL)

