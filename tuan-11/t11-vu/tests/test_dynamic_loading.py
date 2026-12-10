import pytest
from selenium.common.exceptions import TimeoutException
from pages.dynamic_loading_page import DynamicLoadingPage


@pytest.mark.dynamic_loading
@pytest.mark.parametrize("example_num", [1, 2])
def test_dynamic_loading_shows_hello_world(driver, example_num):
    """Tuần 7 - Chờ Explicit Wait phần tử ẩn (example 1) và render động (example 2)."""
    page = DynamicLoadingPage(driver).open_example(example_num)
    page.click_start()
    assert page.wait_for_finish_text(timeout=10) == "Hello World!"


@pytest.mark.dynamic_loading
def test_dynamic_loading_timeout_when_wait_too_short(driver):
    """Tuần 7 - Trường hợp âm tính: timeout 1s quá ngắn dẫn đến TimeoutException."""
    page = DynamicLoadingPage(driver).open_example(2)
    page.click_start()

    with pytest.raises(TimeoutException):
        page.wait_for_finish_text(timeout=1)

