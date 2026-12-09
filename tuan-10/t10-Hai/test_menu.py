from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_jqueryui_menu():
    driver = webdriver.Chrome()
    wait = WebDriverWait(driver, 10)
    try:
        driver.get("https://the-internet.herokuapp.com/jqueryui/menu")

        enabled = wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, "//*[normalize-space()='Enabled']")
            )
        )
        # Di chuyển chuột đến mục Enabled
        ActionChains(driver).move_to_element(enabled).perform()

        # Chờ mục Downloads hiển thị
        downloads = wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, "//*[normalize-space()='Downloads']")
            )
        )
        
        # Di chuyển chuột đến mục Downloads
        ActionChains(driver).move_to_element(downloads).perform()

        # Chờ mục PDF trong menu con hiển thị
        pdf = wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, "//*[normalize-space()='PDF']")
            )
        )

        assert pdf.is_displayed()

        # Di chuyển chuột lại mục Enabled để hiển thị menu cấp dưới
        ActionChains(driver).move_to_element(enabled).perform()

        # Chờ mục Back to JQuery UI hiển thị
        back_to_jquery = wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, "//a[normalize-space()='Back to JQuery UI']")
            )
        )

        # Lấy đường dẫn href bằng get_attribute()
        duong_dan = back_to_jquery.get_attribute("href")

        assert duong_dan is not None
        assert "jqueryui" in duong_dan

        #  Click vào mục Back to JQuery UI
        cac_tab_cu = set(driver.window_handles)
        back_to_jquery.click()

        # Chờ trang được chuyển hướng hoặc mở tab mới
        wait.until(
            lambda d: len(d.window_handles) > len(cac_tab_cu)
            or "jqueryui" in d.current_url
        )

        # Kiểm tra xem có tab mới được mở ra hay không
        assert "jqueryui" in driver.current_url

    finally:
        driver.quit()
