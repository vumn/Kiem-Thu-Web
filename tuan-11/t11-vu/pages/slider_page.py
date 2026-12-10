from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from pages.base_page import BasePage


class SliderPage(BasePage):
    """Page Object cho trang /horizontal_slider (Tuần 8)."""

    PATH = "/horizontal_slider"
    SLIDER = (By.CSS_SELECTOR, "input[type='range']")
    VALUE_LABEL = (By.ID, "range")

    def open(self):
        super().open(self.PATH)
        self.wait_visible(self.SLIDER)
        return self

    def get_slider_attributes(self) -> tuple[str, str, str, str]:
        slider = self.wait_visible(self.SLIDER)
        return (
            slider.get_attribute("min"),
            slider.get_attribute("max"),
            slider.get_attribute("step"),
            slider.get_attribute("value"),
        )

    def get_value(self) -> str:
        return self.get_text(self.VALUE_LABEL)

    def click_slider_center(self):
        slider = self.wait_visible(self.SLIDER)
        ActionChains(self.driver).click(slider).perform()
        return self

    def click_slider_left_edge(self):
        slider = self.wait_visible(self.SLIDER)
        left_edge = -(slider.size["width"] / 2)
        ActionChains(self.driver).move_to_element_with_offset(slider, left_edge, 0).click().perform()
        return self

    def send_key(self, key, times: int = 1):
        actions = ActionChains(self.driver)
        for _ in range(times):
            actions.send_keys(key)
        actions.perform()
        return self

    def reset_with_home_key(self):
        slider = self.wait_visible(self.SLIDER)
        slider.click()
        slider.send_keys(Keys.HOME)
        return self

    def drag_by_step_ratio(self, ratio: float):
        """Kéo thanh trượt theo tỉ lệ chiều rộng (ví dụ 0.1 = 10% chiều rộng sang phải)."""
        slider = self.wait_visible(self.SLIDER)
        offset_x = slider.size["width"] * ratio
        ActionChains(self.driver).drag_and_drop_by_offset(slider, offset_x, 0).perform()
        return self

