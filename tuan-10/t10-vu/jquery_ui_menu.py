from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import pytest

url = "https://the-internet.herokuapp.com/jqueryui/menu"

@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.get(url)
    # WebDriverWait(driver, 10).until(
    #     EC.visibility_of_element_located((
    #         By.ID, "menu"
    #     ))
    # )
    yield driver
    driver.quit()

def test_hover_and_navigate_back(driver):
    wait = WebDriverWait(driver, 10)
    actions = ActionChains(driver)

    menu = wait.until(EC.visibility_of_element_located((By.XPATH, "//a[text()='Enabled']")))
    actions.move_to_element(menu).perform()

    back_menu = wait.until(EC.element_to_be_clickable((By.XPATH, "//a[text()='Back to JQuery UI']")))
    back_menu.click()

    assert driver.current_url == "https://the-internet.herokuapp.com/jqueryui"

def test_disabled_menu(driver):
    wait = WebDriverWait(driver, 10)
    actions = ActionChains(driver)

    disabled_li = wait.until(EC.presence_of_element_located((By.ID, "ui-id-1")))
    
    assert "ui-state-disabled" in disabled_li.get_attribute("class")
    assert disabled_li.get_attribute("aria-disabled") == "true"

    actions.move_to_element(disabled_li).perform()
    sub_menu = disabled_li.find_elements(By.TAG_NAME, "ul")
    for sub in sub_menu:
        assert not sub.is_displayed(), "Menu cua disabled hien thi"
