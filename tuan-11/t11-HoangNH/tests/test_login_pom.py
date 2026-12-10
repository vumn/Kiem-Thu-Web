from pages.login_page import LoginPage


def test_login_failed_username(driver):
    page = LoginPage(driver).load()
    page.login("randomUserName", "SuperSecretPassword!")
    assert "Your username is invalid!" in page.get_flash_message()


def test_login_failed_password(driver):
    page = LoginPage(driver).load()
    page.login("tomsmith", "wrongPassword")
    assert "Your password is invalid!" in page.get_flash_message()


def test_login_success(driver):
    page = LoginPage(driver).load()
    page.login("tomsmith", "SuperSecretPassword!")
    page.wait_url_to_be("https://the-internet.herokuapp.com/secure")
    assert "You logged into a secure area!" in page.get_flash_message()
