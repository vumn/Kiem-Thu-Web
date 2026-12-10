from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class HoversPage(BasePage):
    """Page Object cho trang /hovers (Tuần 8)."""

    PATH = "/hovers"
    FIGURES = (By.CSS_SELECTOR, ".figure")

    def open(self):
        super().open(self.PATH)
        self.wait_all_visible(self.FIGURES)
        return self

    def get_figures(self):
        return self.wait_all_visible(self.FIGURES)

    def hover_user(self, index: int):
        figures = self.get_figures()
        self.hover(figures[index])
        return figures[index]

    def get_caption_name(self, index: int) -> str:
        figure = self.get_figures()[index]
        return figure.find_element(By.CSS_SELECTOR, ".figcaption h5").text.strip()

    def is_caption_displayed(self, index: int) -> bool:
        figure = self.get_figures()[index]
        return figure.find_element(By.CSS_SELECTOR, ".figcaption").is_displayed()

    def click_profile_link(self, user_path: str):
        self.click((By.CSS_SELECTOR, f"a[href*='{user_path}']"))
        return self

    def get_raw_profile_link(self, user_path: str):
        return self.find((By.CSS_SELECTOR, f"a[href*='{user_path}']"))

