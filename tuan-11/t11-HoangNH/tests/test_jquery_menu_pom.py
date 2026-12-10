from pages.jquery_menu_page import JQueryMenuPage


def test_enabled_menu_navigate_to_jqueryui(driver):
    page = JQueryMenuPage(driver).load()
    page.hover_enabled()
    page.click_back_to_jqueryui()
    page.wait_url_to_be("https://the-internet.herokuapp.com/jqueryui")
    assert page.current_url == "https://the-internet.herokuapp.com/jqueryui"


def test_enabled_downloads_submenu_attributes(driver):
    page = JQueryMenuPage(driver).load()
    page.hover_enabled()
    page.hover_downloads()

    expected_links = {
        "PDF": "/download/jqueryui/menu/menu.pdf",
        "CSV": "/download/jqueryui/menu/menu.csv",
        "Excel": "/download/jqueryui/menu/menu.xls",
    }
    for label, suffix in expected_links.items():
        href = page.get_submenu_href(label)
        assert href is not None and href.endswith(suffix)


def test_disabled_menu_cannot_open_submenu(driver):
    page = JQueryMenuPage(driver).load()
    disabled_li = page.get_disabled_item()
    assert "ui-state-disabled" in disabled_li.get_attribute("class")
    assert disabled_li.get_attribute("aria-disabled") == "true"

    page.hover(disabled_li)
    assert not page.is_downloads_displayed()
