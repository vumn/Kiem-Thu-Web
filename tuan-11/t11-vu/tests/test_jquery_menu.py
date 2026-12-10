import os
import pytest
from pages.jquery_menu_page import JQueryMenuPage
from utils.file_helper import wait_for_file


@pytest.mark.menu
def test_enabled_menu_navigate_to_jqueryui(driver):
    """Tuần 10 - Rê chuột vào Enabled -> click Back to JQuery UI -> chuyển đúng /jqueryui."""
    page = JQueryMenuPage(driver).open()
    page.click_back_to_jqueryui()
    assert page.get_current_url() == page.JQUERY_UI_URL


@pytest.mark.menu
def test_enabled_downloads_submenu_hrefs(driver):
    """Tuần 10 - Kiểm tra href của các mục tải xuống PDF, CSV, Excel trong submenu Downloads."""
    page = JQueryMenuPage(driver).open()
    page.hover_downloads()

    expected_links = {
        "PDF": "/download/jqueryui/menu/menu.pdf",
        "CSV": "/download/jqueryui/menu/menu.csv",
        "Excel": "/download/jqueryui/menu/menu.xls",
    }

    for label, suffix in expected_links.items():
        href = page.get_download_href(label)
        assert href is not None and href.endswith(suffix)


@pytest.mark.menu
def test_disabled_menu_cannot_open_submenu(driver):
    """Tuần 10 - Trường hợp âm tính: mục Disabled bị vô hiệu hóa và không mở menu con."""
    page = JQueryMenuPage(driver).open()

    css_class, aria_disabled = page.get_disabled_item_attributes()
    assert "ui-state-disabled" in css_class
    assert aria_disabled == "true"

    page.hover_disabled()
    assert not page.is_downloads_displayed()


@pytest.mark.menu
@pytest.mark.parametrize(
    "menu_label, expected_filename",
    [
        ("CSV", "menu.csv"),
        ("PDF", "menu.pdf"),
        ("Excel", "menu.xls"),
    ],
)
def test_download_all_formats(download_driver, menu_label, expected_filename):
    """Tuần 10 - Tải file PDF, CSV, Excel từ menu nhiều cấp và xác minh file không rỗng."""
    page = JQueryMenuPage(download_driver).open()
    page.click_download_option(menu_label)

    downloaded_path = wait_for_file(download_driver.download_dir, expected_filename)
    assert downloaded_path is not None, f"Không tìm thấy file {expected_filename} sau khi tải"
    assert os.path.getsize(downloaded_path) > 0, f"File {expected_filename} tải về bị rỗng"

