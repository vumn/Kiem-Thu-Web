from selenium.webdriver.common.keys import Keys

from pages.inputs_keys_page import InputsPage, KeyPressesPage


def test_input_number_and_clear(driver):
    page = InputsPage(driver).load()
    page.send_keys_to_input("123")
    assert page.get_value() == "123"

    page.clear_input()
    assert page.get_value() == ""


def test_input_arrow_up_and_ignore_letters(driver):
    page = InputsPage(driver).load()
    page.send_keys_to_input("5")
    page.send_keys_to_input(Keys.ARROW_UP)
    assert page.get_value() == "6"

    # Trường hợp âm tính: input[type='number'] không nhận chữ cái
    page.clear_input()
    page.send_keys_to_input("abc")
    assert page.get_value() == ""


def test_key_press_special_keys(driver):
    page = KeyPressesPage(driver).load()
    page.press_key(Keys.SPACE)
    assert page.get_result_text() == "You entered: SPACE"

    page.press_key(Keys.TAB)
    assert page.get_result_text() == "You entered: TAB"
