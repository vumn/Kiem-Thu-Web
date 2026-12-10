from locators import JQueryMenuPageLocators
from pages.base_page import BasePage


class JQueryMenuPage(BasePage):
    """Page Object cho trang /jqueryui/menu (Tuần 10 - W1)."""

    PATH = "/jqueryui/menu"

    def load(self):
        self.open(self.PATH)
        self.wait_visible(JQueryMenuPageLocators.MENU)
        return self

    def hover_enabled(self):
        enabled = self.wait_visible(JQueryMenuPageLocators.ENABLED_LINK)
        self.hover(enabled)

    def hover_downloads(self):
        downloads = self.wait_visible(JQueryMenuPageLocators.DOWNLOADS_LINK)
        self.hover(downloads)

    def click_back_to_jqueryui(self):
        self.click(JQueryMenuPageLocators.BACK_TO_JQUERYUI)

    def get_submenu_href(self, label: str) -> str | None:
        return self.wait_visible(JQueryMenuPageLocators.link_by_text(label)).get_attribute("href")

    def get_disabled_item(self):
        return self.wait_visible(JQueryMenuPageLocators.DISABLED_ITEM)

    def is_downloads_displayed(self) -> bool:
        return self.find(JQueryMenuPageLocators.DOWNLOADS_LINK).is_displayed()
