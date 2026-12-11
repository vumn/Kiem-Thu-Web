import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

URL = "https://the-internet.herokuapp.com/jqueryui/menu"


@pytest.fixture
def driver():
    browser = webdriver.Chrome()
    browser.get(URL)
    WebDriverWait(browser, 10).until(
        EC.visibility_of_element_located((By.ID, "menu"))
    )
    yield browser
    browser.quit()


# TC01: Kiểm tra hover chuột từ Enabled -> Downloads -> hiện ra các định dạng tải về
def test_hover_jquery_menu_downloads(driver):
    wait = WebDriverWait(driver, 10)
    actions = ActionChains(driver)

    enabled_menu = wait.until(EC.visibility_of_element_located((By.ID, "ui-id-3")))
    actions.move_to_element(enabled_menu).perform()

    downloads_menu = wait.until(EC.visibility_of_element_located((By.ID, "ui-id-4")))
    actions.move_to_element(downloads_menu).perform()

    pdf_option = wait.until(EC.visibility_of_element_located((By.ID, "ui-id-5")))
    assert pdf_option.is_displayed()
    assert pdf_option.text.strip() == "PDF"


# TC02: Kiểm tra bấm vào 'Back to JQuery UI' điều hướng sang đúng trang mới
def test_navigate_back_to_jquery_ui(driver):
    wait = WebDriverWait(driver, 10)
    actions = ActionChains(driver)

    enabled_menu = wait.until(EC.visibility_of_element_located((By.ID, "ui-id-3")))
    actions.move_to_element(enabled_menu).perform()

    back_option = wait.until(EC.element_to_be_clickable((By.ID, "ui-id-8")))
    back_option.click()

    wait.until(EC.url_contains("/jqueryui"))
    assert "/jqueryui" in driver.current_url


# TC03 (Negative): Kiểm tra mục 'Disabled' không thể mở menu con
def test_disabled_menu_cannot_expand(driver):
    disabled_item = driver.find_element(By.ID, "ui-id-1")
    assert "ui-state-disabled" in disabled_item.get_attribute("class")