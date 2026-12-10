import pytest
from pages.home_page import HomePage


@pytest.mark.smoke
def test_home_page_title(driver):
    """Tuần 4 - Smoke test: mở trang chủ và kiểm tra tiêu đề trang."""
    page = HomePage(driver).open()
    assert page.get_title() == "The Internet"
    assert "Welcome to the-internet" in page.get_heading_text()

