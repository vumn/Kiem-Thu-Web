from selenium.webdriver.support.ui import WebDriverWait

from locators import TablesPageLocators
from pages.base_page import BasePage


class TablesPage(BasePage):
    """Page Object cho trang /tables (Tuần 9 - W1)."""

    PATH = "/tables"

    def load(self):
        self.open(self.PATH)
        self.wait_visible(TablesPageLocators.TABLE_1)
        return self

    def get_table1_headers(self) -> list[str]:
        table1 = self.find(TablesPageLocators.TABLE_1)
        return [th.text.strip() for th in table1.find_elements(*TablesPageLocators.TABLE_1_HEADERS)]

    def get_table1_row_count(self) -> int:
        return len(self.find_all(TablesPageLocators.TABLE_1_ROWS))

    def click_table1_header(self, col_index: int):
        locator = TablesPageLocators.table1_header(col_index)
        header = self.wait_clickable(locator)
        prev_class = header.get_attribute("class") or ""
        header.click()
        WebDriverWait(self.driver, self.timeout).until(
            lambda d: (d.find_element(*locator).get_attribute("class") or "") != prev_class
        )

    def get_table1_column_texts(self, col_index: int) -> list[str]:
        cells = self.find_all(TablesPageLocators.table1_column_cells(col_index))
        return [cell.text.strip() for cell in cells]

    def get_table2_due_by_email(self, target_email: str) -> str | None:
        for row in self.find_all(TablesPageLocators.TABLE_2_ROWS):
            email = row.find_element(*TablesPageLocators.EMAIL_CELL).text.strip()
            if email == target_email:
                return row.find_element(*TablesPageLocators.DUES_CELL).text.strip()
        return None

    def click_table1_action(self, last_name: str, action: str):
        self.click(TablesPageLocators.table1_action_link(last_name, action))

    def find_table1_cells_with_text(self, text: str):
        return self.find_all(TablesPageLocators.table1_cell_by_text(text))
