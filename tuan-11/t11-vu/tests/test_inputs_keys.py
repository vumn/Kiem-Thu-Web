import pytest
from selenium.webdriver.common.keys import Keys
from pages.inputs_page import InputsPage
from pages.key_presses_page import KeyPressesPage


@pytest.mark.inputs
def test_input_number_and_clear(driver):
    """Tuần 6 - Nhập số vào ô input, kiểm tra giá trị và xóa bằng clear()."""
    page = InputsPage(driver).open()

    page.enter_value("123")
    assert page.get_value() == "123"

    page.clear_value()
    assert page.get_value() == ""


@pytest.mark.inputs
def test_input_arrow_up_increments_value(driver):
    """Tuần 6 - Dùng phím ARROW_UP để tăng giá trị số."""
    page = InputsPage(driver).open()

    page.enter_value("5").press_arrow_up()
    assert page.get_value() == "6"


@pytest.mark.inputs
@pytest.mark.parametrize(
    "key, expected_text",
    [
        (Keys.ENTER, "You entered: ENTER"),
        (Keys.TAB, "You entered: TAB"),
        (Keys.ESCAPE, "You entered: ESCAPE"),
    ],
)
def test_key_presses(driver, key, expected_text):
    """Tuần 6 - Kiểm tra ghi nhận các phím đặc biệt trên /key_presses."""
    page = KeyPressesPage(driver).open()
    page.press_key(key)
    assert page.get_result_text() == expected_text

