from pages.tables_page import TablesPage


def test_table1_structure(driver):
    page = TablesPage(driver).load()
    assert page.get_table1_headers() == [
        "Last Name",
        "First Name",
        "Email",
        "Due",
        "Web Site",
        "Action",
    ]
    assert page.get_table1_row_count() == 4


def test_sort_last_name_table1(driver):
    page = TablesPage(driver).load()
    page.click_table1_header(1)
    asc = page.get_table1_column_texts(1)
    assert asc == sorted(asc)

    page.click_table1_header(1)
    desc = page.get_table1_column_texts(1)
    assert desc == sorted(desc, reverse=True)


def test_sort_due_amount_table1(driver):
    page = TablesPage(driver).load()
    page.click_table1_header(4)
    asc = [float(v.replace("$", "")) for v in page.get_table1_column_texts(4)]
    assert asc == sorted(asc)

    page.click_table1_header(4)
    desc = [float(v.replace("$", "")) for v in page.get_table1_column_texts(4)]
    assert desc == sorted(desc, reverse=True)


def test_table2_find_user_and_actions(driver):
    page = TablesPage(driver).load()
    assert page.get_table2_due_by_email("jsmith@gmail.com") == "$50.00"

    page.click_table1_action("Bach", "edit")
    assert page.current_url.endswith("#edit")

    page.click_table1_action("Bach", "delete")
    assert page.current_url.endswith("#delete")

    assert page.find_table1_cells_with_text("khongtontai@example.com") == []
