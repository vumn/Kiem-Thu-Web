import pytest
from pages.login_page import LoginPage


@pytest.mark.login
@pytest.mark.parametrize(
    "username, password, expected_error",
    [
        ("randomUserName", "SuperSecretPassword!", "Your username is invalid!"),
        ("tomsmith", "wrongPassword", "Your password is invalid!"),
        ("", "", "Your username is invalid!"),
    ],
)
def test_login_failed(driver, username, password, expected_error):
    """Tuần 5 - Đăng nhập thất bại với thông tin không hợp lệ."""
    page = LoginPage(driver).open()
    page.login(username, password)
    assert expected_error in page.get_flash_message()


@pytest.mark.login
def test_login_success(driver):
    """Tuần 5 - Đăng nhập thành công và chuyển hướng sang /secure."""
    page = LoginPage(driver).open()
    page.login("tomsmith", "SuperSecretPassword!")

    assert page.wait_for_secure_page()
    assert page.is_flash_displayed()
    assert "You logged into a secure area!" in page.get_flash_message()

