import pytest
from pages.tables_page import TablesPage


@pytest.mark.tables
def test_table1_structure(driver):
    """Tuần 9 - Kiểm tra số bảng, tiêu đề cột và số dòng dữ liệu của Table 1."""
    page = TablesPage(driver).open()

    assert page.get_tables_count() == 2
    assert page.get_headers("table1") == [
        "Last Name",
        "First Name",
        "Email",
        "Due",
        "Web Site",
        "Action",
    ]
    assert page.get_row_count("table1") == 4


@pytest.mark.tables
def test_sort_last_name_table1(driver):
    """Tuần 9 - Sắp xếp cột Last Name tăng dần rồi giảm dần."""
    page = TablesPage(driver).open()

    page.sort_by_column(1, "table1")
    asc_values = page.get_column_texts(1, "table1")
    assert asc_values == sorted(asc_values)

    page.sort_by_column(1, "table1")
    desc_values = page.get_column_texts(1, "table1")
    assert desc_values == sorted(desc_values, reverse=True)


@pytest.mark.tables
def test_sort_due_amount_table1(driver):
    """Tuần 9 - Sắp xếp cột Due theo giá trị số tăng dần và giảm dần."""
    page = TablesPage(driver).open()

    page.sort_by_column(4, "table1")
    asc_amounts = page.get_due_amounts("table1")
    assert asc_amounts == sorted(asc_amounts)

    page.sort_by_column(4, "table1")
    desc_amounts = page.get_due_amounts("table1")
    assert desc_amounts == sorted(desc_amounts, reverse=True)


@pytest.mark.tables
def test_table2_find_user_due_by_email(driver):
    """Tuần 9 - Tìm số tiền Due của người dùng cụ thể trong Table 2 theo email."""
    page = TablesPage(driver).open()
    assert page.get_due_by_email_table2("jsmith@gmail.com") == "$50.00"


@pytest.mark.tables
def test_table_action_links_and_missing_user(driver):
    """Tuần 9 - Kiểm tra link edit/delete cập nhật URL và kiểm tra email không tồn tại."""
    page = TablesPage(driver).open()

    page.click_row_action("Bach", "edit", "table1")
    assert page.get_current_url().endswith("#edit")

    page.click_row_action("Bach", "delete", "table1")
    assert page.get_current_url().endswith("#delete")

    assert not page.has_cell_text("khongtontai@example.com", "table1")

