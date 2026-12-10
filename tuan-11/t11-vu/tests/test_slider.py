import pytest
from selenium.webdriver.common.keys import Keys
from pages.slider_page import SliderPage


@pytest.mark.interactions
def test_slider_default_attributes(driver):
    """Tuần 8 - Kiểm tra các thuộc tính mặc định (min, max, step, value) của slider."""
    page = SliderPage(driver).open()
    assert page.get_slider_attributes() == ("0.0", "5.0", "0.5", "0")


@pytest.mark.interactions
def test_slider_keyboard_interactions(driver):
    """Tuần 8 - Kiểm tra tăng/giảm giá trị slider bằng các phím mũi tên và phím HOME."""
    page = SliderPage(driver).open()

    page.click_slider_center()
    assert page.get_value() == "2.5"

    page.send_key(Keys.ARROW_UP)
    assert page.get_value() == "3"

    page.send_key(Keys.ARROW_RIGHT)
    assert page.get_value() == "3.5"

    page.send_key(Keys.ARROW_DOWN)
    assert page.get_value() == "3"

    page.send_key(Keys.ARROW_LEFT)
    assert page.get_value() == "2.5"

    page.reset_with_home_key()
    assert page.get_value() == "0"


@pytest.mark.interactions
def test_slider_mouse_drag(driver):
    """Tuần 8 - Kiểm tra kéo thanh trượt bằng chuột."""
    page = SliderPage(driver).open()

    page.click_slider_left_edge()
    assert page.get_value() == "0"

    page.drag_by_step_ratio(0.1)
    assert page.get_value() == "3"

    page.drag_by_step_ratio(-0.1)
    assert page.get_value() == "2"


@pytest.mark.interactions
def test_slider_boundary_clamp(driver):
    """Tuần 8 - Trường hợp biên: nhấn giảm dưới 0 hoặc tăng quá 5 vẫn giữ trong [0, 5]."""
    page = SliderPage(driver).open()

    page.click_slider_left_edge()
    assert page.get_value() == "0"

    page.send_key(Keys.ARROW_LEFT, times=2)
    assert page.get_value() == "0"

    page.send_key(Keys.ARROW_RIGHT, times=12)
    assert page.get_value() == "5"

