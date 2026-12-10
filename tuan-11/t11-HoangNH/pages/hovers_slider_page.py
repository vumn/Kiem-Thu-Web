from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys

from locators import HorizontalSliderPageLocators, HoversPageLocators
from pages.base_page import BasePage


class HoversPage(BasePage):
    """Page Object cho trang /hovers (Tuần 8 - W1)."""

    PATH = "/hovers"

    def load(self):
        self.open(self.PATH)
        self.wait_all_visible(HoversPageLocators.FIGURES)
        return self

    def hover_figure(self, index: int):
        figures = self.wait_all_visible(HoversPageLocators.FIGURES)
        self.hover(figures[index])

    def click_profile(self, expected_path: str):
        self.click(HoversPageLocators.profile_link(expected_path))
        self.wait_url_contains(expected_path)

    def get_profile_link(self, expected_path: str):
        return self.find(HoversPageLocators.profile_link(expected_path))


class HorizontalSliderPage(BasePage):
    """Page Object cho trang /horizontal_slider (Tuần 8 - W1)."""

    PATH = "/horizontal_slider"

    def load(self):
        self.open(self.PATH)
        self.wait_visible(HorizontalSliderPageLocators.SLIDER)
        return self

    def get_attributes(self) -> tuple[str, str, str, str]:
        slider = self.wait_visible(HorizontalSliderPageLocators.SLIDER)
        return (
            slider.get_attribute("min"),
            slider.get_attribute("max"),
            slider.get_attribute("step"),
            slider.get_attribute("value"),
        )

    def get_value_text(self) -> str:
        return self.wait_visible(HorizontalSliderPageLocators.VALUE_LABEL).text

    def click_center(self):
        slider = self.wait_visible(HorizontalSliderPageLocators.SLIDER)
        ActionChains(self.driver).click(slider).perform()

    def click_left_edge(self):
        slider = self.wait_visible(HorizontalSliderPageLocators.SLIDER)
        left_edge = -(slider.size["width"] / 2)
        ActionChains(self.driver).move_to_element_with_offset(slider, left_edge, 0).click().perform()

    def press_arrow_keys(self, *keys):
        actions = ActionChains(self.driver)
        for key in keys:
            actions.send_keys(key)
        actions.perform()

    def drag_by_step(self, forward: bool = True):
        slider = self.wait_visible(HorizontalSliderPageLocators.SLIDER)
        step = slider.size["width"] / 10
        offset = step if forward else -step
        ActionChains(self.driver).drag_and_drop_by_offset(slider, offset, 0).perform()
