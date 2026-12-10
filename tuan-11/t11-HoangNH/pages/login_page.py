from locators import LoginPageLocators
from pages.base_page import BasePage


class LoginPage(BasePage):
    """Page Object cho trang đăng nhập /login (Tuần 5)."""

    PATH = "/login"

    def load(self):
        return self.open(self.PATH)

    def login(self, username: str, password: str):
        self.type_text(LoginPageLocators.USERNAME_INPUT, username)
        self.type_text(LoginPageLocators.PASSWORD_INPUT, password)
        self.click(LoginPageLocators.SUBMIT_BUTTON)

    def get_flash_message(self) -> str:
        return self.wait_visible(LoginPageLocators.FLASH_MESSAGE).text
