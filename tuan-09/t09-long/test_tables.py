
import re
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By


URL = "https://the-internet.herokuapp.com/tables"


@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--headless=new")
    options.add_argument("--window-size=1920,1080")

    browser = webdriver.Chrome(options=options)
    browser.get(URL)

    yield browser

    browser.quit()


def get_table_data(table):
    """Extract headers and rows from a table."""
    headers = [
        th.text.strip()
        for th in table.find_elements(By.XPATH, ".//thead/tr/th")
    ]

    rows = []
    for row in table.find_elements(By.CSS_SELECTOR, "tbody tr"):
        cells = row.find_elements(By.TAG_NAME, "td")
        rows.append([cell.text.strip() for cell in cells])

    return headers, rows


def test_table_display(driver):
    """Check that both tables are displayed."""
    tables = driver.find_elements(By.TAG_NAME, "table")

    assert len(tables) == 2

    for table in tables:
        assert table.is_displayed()


def test_table_structure(driver):
    """Check the number of columns and data rows."""
    tables = driver.find_elements(By.TAG_NAME, "table")

    for table in tables:
        headers, rows = get_table_data(table)

        assert len(headers) == 6
        assert len(rows) == 4

        for row in rows:
            assert len(row) == 6


def test_extract_table_data(driver):
    """Check that table data can be extracted correctly."""
    tables = driver.find_elements(By.TAG_NAME, "table")

    headers, rows = get_table_data(tables[0])

    assert headers[0] == "Last Name"
    assert headers[1] == "First Name"

    last_names = [row[0] for row in rows]

    assert "Smith" in last_names
    assert "Bach" in last_names
    assert "Doe" in last_names
    assert "Conway" in last_names


def test_sort_last_name(driver):
    """Sort extracted last names alphabetically."""
    table = driver.find_elements(By.TAG_NAME, "table")[0]

    _, rows = get_table_data(table)

    actual_names = [row[0] for row in rows]
    sorted_names = sorted(actual_names)

    assert sorted_names == [
        "Bach", "Conway", "Doe", "Smith"
    ]


def test_sort_due_amount(driver):
    """Sort Due values numerically."""
    table = driver.find_elements(By.TAG_NAME, "table")[0]

    _, rows = get_table_data(table)

    actual_due = [
        float(re.sub(r"[$,]", "", row[3]))
        for row in rows
    ]

    sorted_due = sorted(actual_due)

    assert sorted_due == [50.00, 50.00, 51.00, 100.00]


def test_edit_delete_links(driver):
    """Check Edit and Delete links in every data row."""
    table = driver.find_elements(By.TAG_NAME, "table")[0]

    rows = table.find_elements(By.CSS_SELECTOR, "tbody tr")

    for row in rows:
        links = row.find_elements(By.TAG_NAME, "a")

        assert len(links) == 2
        assert links[0].text.strip() == "edit"
        assert links[1].text.strip() == "delete"
