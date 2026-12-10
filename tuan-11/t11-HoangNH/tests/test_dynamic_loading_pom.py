import pytest
from selenium.common.exceptions import TimeoutException

from pages.dynamic_loading_page import DynamicLoadingPage


def test_dynamic_loading_1_hidden_element(driver):
    page = DynamicLoadingPage(driver).load_example(1)
    page.click_start()
    assert page.wait_finish_text() == "Hello World!"


def test_dynamic_loading_2_rendered_element(driver):
    page = DynamicLoadingPage(driver).load_example(2)
    page.click_start()
    assert page.wait_finish_text(use_header=True) == "Hello World!"


def test_dynamic_loading_2_timeout_when_wait_too_short(driver):
    page = DynamicLoadingPage(driver).load_example(2)
    page.click_start()
    with pytest.raises(TimeoutException):
        page.wait_finish_text(use_header=True, timeout=1)
