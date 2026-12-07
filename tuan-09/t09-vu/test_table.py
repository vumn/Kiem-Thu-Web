from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import pytest

url = "https://the-internet.herokuapp.com/tables"

@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.get(url)

    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.ID, "table1"))
    )
    yield driver
    driver.quit()

# lấy danh sách text của tất cả các ô trông 1 cột
def get_column_data(driver, table_id, col_index):
    cells = driver.find_elements(By.XPATH, f"table[@id='{table_id}/tbody/tr/td[{col_index}]']")
    return [cell.text.strip() for cell in cells]

# sắp xếp cột last name theo chiều tăng và giảm
def test_sort_last_name(driver):
    last_name_header = driver.find_element(By.XPATH, "//table[@id='table1']/thead/tr/th[1]")

    last_name_header.click()
    actual_asc = get_column_data(driver, "table1", 1)
    expected_asc = sorted(actual_asc)
    assert actual_asc == expected_asc, "Lỗi sắp xếp tăng dần"

    last_name_header.click()
    actual_desc = get_column_data(driver, "table1", 1)
    expected_desc = sorted(actual_desc, reverse=True)
    assert actual_desc == expected_desc, "Lỗi sắp xếp giảm dần"

# sắp xếp cột Due theo giá trị số tiền
def test_sort_due_amount(driver):
    due_header = driver.find_element(By.XPATH, "//table[@id='table1']/thead/tr/th[4]")

    due_header.click()
    raw_asc = get_column_data(driver, "tabl1", 4)
    actual_asc = [float(val.replace("$", "")) for val in raw_asc]
    expected_asc = sorted(actual_asc)
    assert actual_asc == expected_asc, "Lỗi sắp xếp tiền tăng dần"

    due_header.click()
    raw_desc = get_column_data(driver, "table1", 4)
    actual_desc = [float(val.replace("$", "")) for val in raw_desc]
    expected_desc = sorted(actual_desc, reverse=True)
    assert actual_desc == expected_desc, "Lỗi sort Due giảm dần"


def test_get_specific_user_due_table2(driver):
    rows = driver.find_elements(By.CSS_SELECTOR, "#table2 tbody tr")
    target_due = None

    for row in rows:
        email = row.find_element(By.CSS_SELECTOR, "td.email").text.strip()
        if email == "jsmith@gmail.com":
            target_due = row.find_element(By.CSS_SELECTOR, "td.dues").text.strip()
            break
    assert target_due == "$50.00", f"Sai so tien"

# test 2 nut edit va delete (check tren url)
def test_action_edit_delete(driver):
    edit_btn = driver.find_element(
        By.XPATH, "//table[@id='table1']//td[text()='Bach']/following-sibling::td/a[text()='edit']"
    )
    edit_btn.click()
    assert driver.current_url.endswith("#edit"), "URL khong chua '#edit'"

    delete_btn = driver.find_element(
        By.XPATH, "//table[@id='table1']//td[text()='Bach']/following-sibling::td/a[text()='delete']"
    )
    delete_btn.click()
    assert driver.current_url.endswith("#delete"), "URL khong chua '#edit'"

