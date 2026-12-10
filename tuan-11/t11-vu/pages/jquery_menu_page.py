from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class JQueryMenuPage(BasePage):
    """Page Object cho trang /jqueryui/menu (Tuần 10 - JQuery UI Menus & Download)."""

    PATH = "/jqueryui/menu"
    JQUERY_UI_URL = f"{BasePage.BASE_URL}/jqueryui"

    MENU_ROOT = (By.ID, "menu")
    DISABLED_LI = (By.ID, "ui-id-1")
    ENABLED_ITEM = (By.XPATH, "//a[normalize-space()='Enabled']")
    DOWNLOADS_ITEM = (By.XPATH, "//a[normalize-space()='Downloads']")
    BACK_TO_JQUERYUI_ITEM = (By.XPATH, "//a[normalize-space()='Back to JQuery UI']")

    def open(self):
        super().open(self.PATH)
        self.wait_visible(self.MENU_ROOT)
        return self

    def hover_enabled(self):
        self.hover(self.ENABLED_ITEM)
        return self

    def hover_downloads(self):
        self.hover_enabled()
        self.hover(self.DOWNLOADS_ITEM)
        return self

    def click_back_to_jqueryui(self):
        self.hover_enabled()
        self.click(self.BACK_TO_JQUERYUI_ITEM)
        self.wait_url_to_be(self.JQUERY_UI_URL)
        return self

    def _download_option_locator(self, label: str):
        return (By.XPATH, f"//a[normalize-space()='{label}']")

    def get_download_href(self, label: str) -> str | None:
        option = self.wait_visible(self._download_option_locator(label))
        return option.get_attribute("href")

    def click_download_option(self, label: str):
        self.hover_downloads()
        self.click(self._download_option_locator(label))
        return self

    def get_disabled_item_attributes(self) -> tuple[str, str]:
        disabled_li = self.wait_visible(self.DISABLED_LI)
        return (
            disabled_li.get_attribute("class") or "",
            disabled_li.get_attribute("aria-disabled") or "",
        )

    def hover_disabled(self):
        self.hover(self.DISABLED_LI)
        return self

    def is_downloads_displayed(self) -> bool:
        return self.find(self.DOWNLOADS_ITEM).is_displayed()

