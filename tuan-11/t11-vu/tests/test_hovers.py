import pytest
from selenium.common.exceptions import ElementNotInteractableException
from pages.hovers_page import HoversPage


@pytest.mark.interactions
@pytest.mark.parametrize(
    "index, expected_name, expected_url",
    [
        (0, "name: user1", "/users/1"),
        (1, "name: user2", "/users/2"),
        (2, "name: user3", "/users/3"),
    ],
)
def test_hover_and_navigate_user_profile(driver, index, expected_name, expected_url):
    """Tuần 8 - Rê chuột vào từng ảnh, kiểm tra caption và điều hướng đúng profile."""
    page = HoversPage(driver).open()

    page.hover_user(index)
    assert page.is_caption_displayed(index)
    assert page.get_caption_name(index) == expected_name

    page.click_profile_link(expected_url)
    assert page.wait_url_contains(expected_url)
    assert expected_url in page.get_current_url()


@pytest.mark.interactions
def test_hover_link_not_clickable_without_hover(driver):
    """Tuần 8 - Trường hợp âm tính: click link profile khi chưa hover -> ElementNotInteractableException."""
    page = HoversPage(driver).open()
    link = page.get_raw_profile_link("/users/1")

    assert not link.is_displayed()
    with pytest.raises(ElementNotInteractableException):
        link.click()

