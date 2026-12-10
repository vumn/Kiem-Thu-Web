import pytest
from selenium.common.exceptions import ElementNotInteractableException
from selenium.webdriver.common.keys import Keys

from pages.hovers_slider_page import HorizontalSliderPage, HoversPage


@pytest.mark.parametrize(
    "index, expected_url", [(0, "/users/1"), (1, "/users/2"), (2, "/users/3")]
)
def test_hover_users(driver, index, expected_url):
    page = HoversPage(driver).load()
    page.hover_figure(index)
    page.click_profile(expected_url)
    assert expected_url in page.current_url


def test_hover_link_not_clickable_without_hover(driver):
    page = HoversPage(driver).load()
    link = page.get_profile_link("/users/1")
    assert not link.is_displayed()
    with pytest.raises(ElementNotInteractableException):
        link.click()


def test_slider_default_values(driver):
    page = HorizontalSliderPage(driver).load()
    assert page.get_attributes() == ("0.0", "5.0", "0.5", "0")


def test_slider_keyboard_interactions(driver):
    page = HorizontalSliderPage(driver).load()
    page.click_center()
    assert page.get_value_text() == "2.5"

    page.press_arrow_keys(Keys.ARROW_UP)
    assert page.get_value_text() == "3"

    page.press_arrow_keys(Keys.ARROW_RIGHT)
    assert page.get_value_text() == "3.5"

    page.press_arrow_keys(Keys.ARROW_DOWN)
    assert page.get_value_text() == "3"

    page.press_arrow_keys(Keys.ARROW_LEFT)
    assert page.get_value_text() == "2.5"


def test_slider_mouse_and_bounds(driver):
    page = HorizontalSliderPage(driver).load()
    page.click_left_edge()
    assert page.get_value_text() == "0"

    page.drag_by_step(forward=True)
    assert page.get_value_text() == "3"

    page.drag_by_step(forward=False)
    assert page.get_value_text() == "2"

    page.click_left_edge()
    page.press_arrow_keys(Keys.ARROW_LEFT, Keys.ARROW_LEFT)
    assert page.get_value_text() == "0"
