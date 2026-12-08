import os
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import pytest

@pytest.fixture
def driver(tmp_path):
    download_dir = str(tmp_path)

    options = webdriver.ChromeOptions()
    prefs = {
        "download.default_directory":download_dir,
        "download.prompt_for_download": False,
        "directory_upgrade": True,
        "safebrowsing.enabled": True
    }
    options.add_experimental_option("prefs", prefs)

    driver = webdriver.Chrome(options=options)
    driver.get("https://the-internet.herokuapp.com/jqueryui/menu")

    driver.download_dir = download_dir
    yield driver
    driver.quit()

def wait_for_file(dir, filename, timeout=10):
    file_path = os.path.join(dir, filename)
    end_time = time.time() + timeout
    while time.time() < end_time:
        if os.path.exists(file_path):
            return file_path
        time.sleep(0.5)
    return None

@pytest.mark.parametrize("menu_text, expected_filename", [
    ("CSV", "menu.csv"),
    ("PDF", "menu.pdf"),
    ("Excel", "menu.xls"),
])


def test_download_all_formats(driver, menu_text, expected_filename):
    wait = WebDriverWait(driver, 10)
    actions = ActionChains(driver)

    enabled = wait.until(EC.visibility_of_element_located((By.XPATH, "//a[text()='Enabled']")))
    actions.move_to_element(enabled).perform()

    downloads = wait.until(EC.visibility_of_element_located((By.XPATH, "//a[text()='Downloads']")))
    actions.move_to_element(downloads).perform()

    file_option = wait.until(EC.element_to_be_clickable((By.XPATH, f"//a[text()='{menu_text}']")))
    file_option.click()

    downloaded_file = wait_for_file(driver.download_dir, expected_filename)
    assert downloaded_file is not None, f"Khong tim thay file {expected_filename} sau khi tai"
    assert os.path.getsize(downloaded_file) > 0, f"File {expected_filename} tai ve rong"