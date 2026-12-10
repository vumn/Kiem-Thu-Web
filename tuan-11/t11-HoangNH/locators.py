from selenium.webdriver.common.by import By


class LoginPageLocators:
    USERNAME_INPUT = (By.NAME, "username")
    PASSWORD_INPUT = (By.ID, "password")
    SUBMIT_BUTTON = (By.CLASS_NAME, "radius")
    FLASH_MESSAGE = (By.ID, "flash")


class InputsPageLocators:
    NUMBER_INPUT = (By.CSS_SELECTOR, "input[type='number']")


class KeyPressesPageLocators:
    TARGET_INPUT = (By.ID, "target")
    RESULT_TEXT = (By.ID, "result")


class DynamicLoadingPageLocators:
    START_BUTTON = (By.TAG_NAME, "button")
    FINISH_DIV = (By.ID, "finish")
    FINISH_HEADER = (By.CSS_SELECTOR, "#finish h4")


class HoversPageLocators:
    FIGURES = (By.CSS_SELECTOR, ".figure")

    @staticmethod
    def profile_link(path: str):
        return (By.CSS_SELECTOR, f"a[href*='{path}']")


class HorizontalSliderPageLocators:
    SLIDER = (By.CSS_SELECTOR, "input[type='range']")
    VALUE_LABEL = (By.ID, "range")


class TablesPageLocators:
    TABLE_1 = (By.ID, "table1")
    TABLE_1_HEADERS = (By.TAG_NAME, "th")
    TABLE_1_ROWS = (By.CSS_SELECTOR, "#table1 tbody tr")
    TABLE_2_ROWS = (By.CSS_SELECTOR, "#table2 tbody tr")
    EMAIL_CELL = (By.CSS_SELECTOR, "td.email")
    DUES_CELL = (By.CSS_SELECTOR, "td.dues")

    @staticmethod
    def table1_header(col_index: int):
        return (By.XPATH, f"//table[@id='table1']/thead/tr/th[{col_index}]")

    @staticmethod
    def table1_column_cells(col_index: int):
        return (By.XPATH, f"//table[@id='table1']/tbody/tr/td[{col_index}]")

    @staticmethod
    def table1_action_link(last_name: str, action: str):
        return (
            By.XPATH,
            f"//table[@id='table1']//td[text()='{last_name}']/following-sibling::td/a[text()='{action}']",
        )

    @staticmethod
    def table1_cell_by_text(text: str):
        return (By.XPATH, f"//table[@id='table1']//td[text()='{text}']")


class JQueryMenuPageLocators:
    MENU = (By.ID, "menu")
    DISABLED_ITEM = (By.ID, "ui-id-1")
    ENABLED_LINK = (By.XPATH, "//a[text()='Enabled']")
    BACK_TO_JQUERYUI = (By.XPATH, "//a[text()='Back to JQuery UI']")
    DOWNLOADS_LINK = (By.XPATH, "//a[text()='Downloads']")

    @staticmethod
    def link_by_text(label: str):
        return (By.XPATH, f"//a[text()='{label}']")
