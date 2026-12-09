import pytest
from selenium import webdriver
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

URL = "https://the-internet.herokuapp.com/jqueryui/menu"


@pytest.fixture(scope="function")
def driver():
    """Khởi tạo Chrome và mở trang JQuery UI Menus trước mỗi test"""
    browser = webdriver.Chrome()
    browser.maximize_window()
    browser.get(URL)
    WebDriverWait(browser, 10).until(
        EC.visibility_of_element_located((By.ID, "menu"))
    )
    yield browser
    browser.quit()


def test_enabled_menu_navigate_to_jqueryui(driver):
    """Rê chuột vào Enabled -> click Back to JQuery UI -> chuyển đúng sang /jqueryui"""
    wait = WebDriverWait(driver, 10)
    actions = ActionChains(driver)

    enabled_item = wait.until(
        EC.visibility_of_element_located((By.XPATH, "//a[text()='Enabled']"))
    )
    actions.move_to_element(enabled_item).perform()

    back_item = wait.until(
        EC.visibility_of_element_located((By.XPATH, "//a[text()='Back to JQuery UI']"))
    )
    back_item.click()

    wait.until(EC.url_to_be("https://the-internet.herokuapp.com/jqueryui"))
    assert driver.current_url == "https://the-internet.herokuapp.com/jqueryui"


def test_enabled_downloads_submenu_attributes(driver):
    """Rê chuột qua menu nhiều cấp Enabled -> Downloads và kiểm tra href của PDF, CSV, Excel"""
    wait = WebDriverWait(driver, 10)
    actions = ActionChains(driver)

    enabled_item = wait.until(
        EC.visibility_of_element_located((By.XPATH, "//a[text()='Enabled']"))
    )
    actions.move_to_element(enabled_item).perform()

    downloads_item = wait.until(
        EC.visibility_of_element_located((By.XPATH, "//a[text()='Downloads']"))
    )
    actions.move_to_element(downloads_item).perform()

    expected_links = {
        "PDF": "/download/jqueryui/menu/menu.pdf",
        "CSV": "/download/jqueryui/menu/menu.csv",
        "Excel": "/download/jqueryui/menu/menu.xls",
    }

    for label, suffix in expected_links.items():
        option = wait.until(
            EC.visibility_of_element_located((By.XPATH, f"//a[text()='{label}']"))
        )
        href = option.get_attribute("href")
        assert href is not None and href.endswith(suffix)


def test_disabled_menu_cannot_open_submenu(driver):
    """Trường hợp âm tính: mục Disabled có thuộc tính vô hiệu hóa và không mở menu con"""
    wait = WebDriverWait(driver, 10)
    actions = ActionChains(driver)

    disabled_li = wait.until(
        EC.visibility_of_element_located((By.ID, "ui-id-1"))
    )
    assert "ui-state-disabled" in disabled_li.get_attribute("class")
    assert disabled_li.get_attribute("aria-disabled") == "true"

    actions.move_to_element(disabled_li).perform()

    # Các mục con thuộc Enabled không hiển thị khi rê vào Disabled
    downloads_item = driver.find_element(By.XPATH, "//a[text()='Downloads']")
    assert not downloads_item.is_displayed()
