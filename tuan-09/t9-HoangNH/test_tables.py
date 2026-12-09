import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

URL = "https://the-internet.herokuapp.com/tables"


@pytest.fixture(scope="function")
def driver():
    """Khởi tạo Chrome và mở trang Sortable Data Tables trước mỗi test"""
    browser = webdriver.Chrome()
    browser.maximize_window()
    browser.get(URL)
    WebDriverWait(browser, 10).until(
        EC.visibility_of_element_located((By.ID, "table1"))
    )
    yield browser
    browser.quit()


def get_column_texts(driver, table_id, col_index):
    """Lấy danh sách text của toàn bộ các ô trong cột col_index (bắt đầu từ 1)"""
    cells = driver.find_elements(
        By.XPATH, f"//table[@id='{table_id}']/tbody/tr/td[{col_index}]"
    )
    return [cell.text.strip() for cell in cells]


def test_table1_structure(driver):
    """Kiểm tra tiêu đề cột và số dòng dữ liệu của Table 1 bằng TAG_NAME và CSS_SELECTOR"""
    table1 = driver.find_element(By.ID, "table1")
    headers = [th.text.strip() for th in table1.find_elements(By.TAG_NAME, "th")]
    rows = driver.find_elements(By.CSS_SELECTOR, "#table1 tbody tr")

    assert headers == ["Last Name", "First Name", "Email", "Due", "Web Site", "Action"]
    assert len(rows) == 4


def test_sort_last_name_table1(driver):
    """Kiểm tra sắp xếp cột Last Name tăng dần rồi giảm dần"""
    last_name_header = driver.find_element(
        By.XPATH, "//table[@id='table1']/thead/tr/th[1]"
    )

    last_name_header.click()
    asc_values = get_column_texts(driver, "table1", 1)
    assert asc_values == sorted(asc_values)

    last_name_header.click()
    desc_values = get_column_texts(driver, "table1", 1)
    assert desc_values == sorted(desc_values, reverse=True)


def test_sort_due_amount_table1(driver):
    """Kiểm tra sắp xếp cột Due theo giá trị số tăng dần và giảm dần"""
    due_header = driver.find_element(
        By.XPATH, "//table[@id='table1']/thead/tr/th[4]"
    )

    due_header.click()
    asc_amounts = [
        float(val.replace("$", "")) for val in get_column_texts(driver, "table1", 4)
    ]
    assert asc_amounts == sorted(asc_amounts)

    due_header.click()
    desc_amounts = [
        float(val.replace("$", "")) for val in get_column_texts(driver, "table1", 4)
    ]
    assert desc_amounts == sorted(desc_amounts, reverse=True)


def test_table2_find_user_by_css(driver):
    """Kiểm tra tìm dữ liệu người dùng cụ thể trong Table 2 bằng CSS Selector"""
    rows = driver.find_elements(By.CSS_SELECTOR, "#table2 tbody tr")
    target_due = None

    for row in rows:
        email = row.find_element(By.CSS_SELECTOR, "td.email").text.strip()
        if email == "jsmith@gmail.com":
            target_due = row.find_element(By.CSS_SELECTOR, "td.dues").text.strip()
            break

    assert target_due == "$50.00"


def test_table_action_links_and_missing_user(driver):
    """Kiểm tra nút edit/delete cập nhật URL và trường hợp tìm email không tồn tại"""
    edit_link = driver.find_element(
        By.XPATH,
        "//table[@id='table1']//td[text()='Bach']/following-sibling::td/a[text()='edit']",
    )
    edit_link.click()
    assert driver.current_url.endswith("#edit")

    delete_link = driver.find_element(
        By.XPATH,
        "//table[@id='table1']//td[text()='Bach']/following-sibling::td/a[text()='delete']",
    )
    delete_link.click()
    assert driver.current_url.endswith("#delete")

    missing = driver.find_elements(
        By.XPATH, "//table[@id='table1']//td[text()='khongtontai@example.com']"
    )
    assert missing == []
