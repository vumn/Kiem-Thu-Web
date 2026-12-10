import os
import sys

import pytest
from selenium import webdriver

sys.path.insert(0, os.path.dirname(__file__))


@pytest.fixture(scope="function")
def driver():
    """Khởi tạo trình duyệt Chrome cho mỗi test case và tự động đóng sau khi chạy xong."""
    browser = webdriver.Chrome()
    browser.maximize_window()
    yield browser
    browser.quit()
