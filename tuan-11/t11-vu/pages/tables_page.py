from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from pages.base_page import BasePage


class TablesPage(BasePage):
    """Page Object cho trang /tables (Tuần 9 - Sortable Data Tables)."""

    PATH = "/tables"
    TABLE1 = (By.ID, "table1")
    TABLE2 = (By.ID, "table2")
    ALL_TABLES = (By.TAG_NAME, "table")

    def open(self):
        super().open(self.PATH)
        self.wait_visible(self.TABLE1)
        WebDriverWait(self.driver, self.timeout).until(
            lambda d: d.execute_script(
                "return document.readyState === 'complete' "
                "&& typeof window.jQuery !== 'undefined' "
                "&& typeof window.jQuery.fn.tablesorter === 'function';"
            )
        )
        return self

    def get_tables_count(self) -> int:
        return len(self.find_all(self.ALL_TABLES))

    def get_headers(self, table_id: str = "table1") -> list[str]:
        table = self.find((By.ID, table_id))
        return [th.text.strip() for th in table.find_elements(By.TAG_NAME, "th")]

    def get_row_count(self, table_id: str = "table1") -> int:
        return len(self.find_all((By.CSS_SELECTOR, f"#{table_id} tbody tr")))

    def get_column_texts(self, col_index: int, table_id: str = "table1") -> list[str]:
        """Lấy danh sách text của cột col_index (bắt đầu từ 1)."""
        cells = self.find_all(
            (By.XPATH, f"//table[@id='{table_id}']/tbody/tr/td[{col_index}]")
        )
        return [cell.text.strip() for cell in cells]

    def get_due_amounts(self, table_id: str = "table1") -> list[float]:
        return [
            float(val.replace("$", "").replace(",", ""))
            for val in self.get_column_texts(4, table_id=table_id)
        ]

    def sort_by_column(self, col_index: int, table_id: str = "table1"):
        locator = (By.XPATH, f"//table[@id='{table_id}']/thead/tr/th[{col_index}]")
        header = self.wait_clickable(locator)
        before_class = header.get_attribute("class") or ""
        header.click()
        WebDriverWait(self.driver, self.timeout).until(
            lambda d: (d.find_element(*locator).get_attribute("class") or "") != before_class
        )
        return self

    def get_due_by_email_table2(self, target_email: str) -> str | None:
        rows = self.find_all((By.CSS_SELECTOR, "#table2 tbody tr"))
        for row in rows:
            email = row.find_element(By.CSS_SELECTOR, "td.email").text.strip()
            if email == target_email:
                return row.find_element(By.CSS_SELECTOR, "td.dues").text.strip()
        return None

    def click_row_action(self, last_name: str, action: str, table_id: str = "table1"):
        locator = (
            By.XPATH,
            f"//table[@id='{table_id}']//td[text()='{last_name}']/following-sibling::td/a[text()='{action}']",
        )
        self.click(locator)
        return self

    def has_cell_text(self, text: str, table_id: str = "table1") -> bool:
        matches = self.find_all(
            (By.XPATH, f"//table[@id='{table_id}']//td[text()='{text}']")
        )
        return len(matches) > 0

