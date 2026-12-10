import pytest
from selenium import webdriver


def pytest_addoption(parser):
    parser.addoption(
        "--headless",
        action="store_true",
        default=False,
        help="Chạy Chrome ở chế độ headless (không mở cửa sổ trình duyệt).",
    )


def _create_chrome_options(headless: bool, download_dir: str | None = None) -> webdriver.ChromeOptions:
    options = webdriver.ChromeOptions()
    if headless:
        options.add_argument("--headless=new")
        options.add_argument("--window-size=1920,1080")

    if download_dir:
        prefs = {
            "download.default_directory": download_dir,
            "download.prompt_for_download": False,
            "directory_upgrade": True,
            "safebrowsing.enabled": True,
        }
        options.add_experimental_option("prefs", prefs)

    return options


@pytest.fixture(scope="function")
def driver(request):
    """Khởi tạo Chrome WebDriver dùng chung cho mỗi test case."""
    headless = request.config.getoption("--headless")
    options = _create_chrome_options(headless=headless)
    browser = webdriver.Chrome(options=options)
    if not headless:
        browser.maximize_window()
    yield browser
    browser.quit()


@pytest.fixture(scope="function")
def download_driver(request, tmp_path):
    """Khởi tạo Chrome WebDriver với thư mục tải file tạm (dùng cho test download Tuần 10)."""
    headless = request.config.getoption("--headless")
    download_dir = str(tmp_path)
    options = _create_chrome_options(headless=headless, download_dir=download_dir)
    browser = webdriver.Chrome(options=options)
    if not headless:
        browser.maximize_window()
    browser.download_dir = download_dir
    yield browser
    browser.quit()

