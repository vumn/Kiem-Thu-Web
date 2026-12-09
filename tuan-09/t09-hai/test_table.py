
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Lấy dữ liệu và sắp xếp bảng
def test_sort_table():
    try :
        driver = webdriver.Chrome()
        driver.get("https://the-internet.herokuapp.com/tables")
        WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.TAG_NAME, "table")))
        # Tìm tất cả bảng bằng TAG_NAME
        danh_sach_bang = driver.find_elements(By.TAG_NAME, "table")
        # Kiểm tra số lượng bảng
        assert len(danh_sach_bang) == 2

        # Tìm bảng thứ nhất bằng CSS_SELECTOR
        bang1 = driver.find_element(By.CSS_SELECTOR, "#table1")

        # Tìm tất cả hàng bằng CSS_SELECTOR
        danh_sach_hang = bang1.find_elements( By.CSS_SELECTOR, "tbody tr") 
        assert len(danh_sach_hang) == 4

        # Lấy dữ liệu cột Last Name bằng TAG_NAME và text
        danh_sach_ten = []

        for hang in danh_sach_hang:
            danh_sach_o = hang.find_elements(By.TAG_NAME, "td")
            danh_sach_ten.append(danh_sach_o[0].text)

        assert danh_sach_ten == ["Smith", "Bach", "Doe", "Conway"]
        # Sắp xếp dữ liệu bằng sorted()
        ket_qua = sorted(danh_sach_ten)

        assert ket_qua == ["Bach", "Conway", "Doe", "Smith"]
    finally:
        driver.quit()


#Tìm hàng và click Edit
def test_click_edit():
    try:
        driver = webdriver.Chrome()
        driver.get("https://the-internet.herokuapp.com/tables")
        
        # Tìm hàng có email jdoe@hotmail.com bằng XPath
        dong = driver.find_element( By.XPATH,"//table[@id='table1']//tr[td[normalize-space()='jdoe@hotmail.com']]")

        # Tìm nút Edit bằng XPath
        nut_edit = dong.find_element(By.XPATH, ".//a[normalize-space()='edit']")

        # Click nút Edit
        nut_edit.click()

        # Kiểm tra kết quả
        WebDriverWait(driver, 5).until( lambda d: d.current_url.endswith("#edit") )
        assert driver.current_url.endswith("#edit")
    finally:
        driver.quit()
