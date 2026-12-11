import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

URL = "https://the-internet.herokuapp.com/tables"


@pytest.fixture
def driver():
    browser = webdriver.Chrome()
    browser.get(URL)
    WebDriverWait(browser, 10).until(
        EC.visibility_of_element_located((By.ID, "table1"))
    )
    yield browser
    browser.quit()


# TC01: Kiểm tra tiêu đề và số lượng bản ghi của Table 1
def test_table1_headers_and_rows(driver):
    headers = [
        th.text.strip()
        for th in driver.find_elements(By.CSS_SELECTOR, "#table1 thead th")
    ]
    rows = driver.find_elements(By.CSS_SELECTOR, "#table1 tbody tr")
    assert headers == ["Last Name", "First Name", "Email", "Due", "Web Site", "Action"]
    assert len(rows) == 4


# TC02: Kiểm tra chức năng sắp xếp cột First Name (tăng dần & giảm dần)
def test_sort_first_name_table1(driver):
    first_name_col = driver.find_element(By.XPATH, "//table[@id='table1']//span[text()='First Name']")
    
    # Bấm lần 1: Sắp xếp A -> Z
    first_name_col.click()
    names_asc = [td.text for td in driver.find_elements(By.XPATH, "//table[@id='table1']/tbody/tr/td[2]")]
    assert names_asc == sorted(names_asc)

    # Bấm lần 2: Sắp xếp Z -> A
    first_name_col.click()
    names_desc = [td.text for td in driver.find_elements(By.XPATH, "//table[@id='table1']/tbody/tr/td[2]")]
    assert names_desc == sorted(names_desc, reverse=True)


# TC03: Kiểm tra lấy thông tin Website và tiền nợ của khách hàng 'Conway' ở Table 2
def test_get_user_info_table2(driver):
    wait = WebDriverWait(driver, 10)
    website = wait.until(
        EC.visibility_of_element_located(
            (By.XPATH, "//table[@id='table2']//td[@class='last-name' and text()='Conway']/following-sibling::td[@class='web-site']")
        )
    )
    assert website.text == "http://www.timconway.com"


# TC04: Kiểm tra bấm nút Edit và Delete cập nhật đúng URL
def test_action_buttons_url(driver):
    wait = WebDriverWait(driver, 10)
    edit_btn = wait.until(
        EC.element_to_be_clickable(
            (By.XPATH, "//table[@id='table1']//td[text()='Doe']/following-sibling::td//a[text()='edit']")
        )
    )
    edit_btn.click()
    assert driver.current_url.endswith("#edit")

    delete_btn = wait.until(
        EC.element_to_be_clickable(
            (By.XPATH, "//table[@id='table1']//td[text()='Doe']/following-sibling::td//a[text()='delete']")
        )
    )
    delete_btn.click()
    assert driver.current_url.endswith("#delete")


# TC05 (Negative): Kiểm tra tìm kiếm dữ liệu không tồn tại trong bảng
def test_search_non_existent_record(driver):
    emails = [
        td.text.strip()
        for td in driver.find_elements(By.XPATH, "//table[@id='table1']/tbody/tr/td[3]")
    ]
    assert "thao.hoang@example.com" not in emails