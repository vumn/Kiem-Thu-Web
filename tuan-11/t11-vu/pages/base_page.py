from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class BasePage:
    """Lớp cha cung cấp các thao tác Selenium/WebDriverWait dùng chung cho mọi Page Object."""

    BASE_URL = "https://the-internet.herokuapp.com"

    def __init__(self, driver, timeout: int = 10):
        self.driver = driver
        self.timeout = timeout

    def open(self, path: str = ""):
        self.driver.get(f"{self.BASE_URL}{path}")
        return self

    def get_title(self) -> str:
        return self.driver.title

    def get_current_url(self) -> str:
        return self.driver.current_url

    def refresh(self):
        self.driver.refresh()
        return self

    def back(self):
        self.driver.back()
        return self

    def find(self, locator):
        return self.driver.find_element(*locator)

    def find_all(self, locator):
        return self.driver.find_elements(*locator)

    def wait_visible(self, locator, timeout: int | None = None):
        return WebDriverWait(self.driver, timeout or self.timeout).until(
            EC.visibility_of_element_located(locator)
        )

    def wait_all_visible(self, locator, timeout: int | None = None):
        return WebDriverWait(self.driver, timeout or self.timeout).until(
            EC.visibility_of_all_elements_located(locator)
        )

    def wait_clickable(self, locator, timeout: int | None = None):
        return WebDriverWait(self.driver, timeout or self.timeout).until(
            EC.element_to_be_clickable(locator)
        )

    def wait_url_contains(self, text: str, timeout: int | None = None) -> bool:
        return WebDriverWait(self.driver, timeout or self.timeout).until(
            EC.url_contains(text)
        )

    def wait_url_to_be(self, url: str, timeout: int | None = None) -> bool:
        return WebDriverWait(self.driver, timeout or self.timeout).until(
            EC.url_to_be(url)
        )

    def click(self, locator, timeout: int | None = None):
        self.wait_clickable(locator, timeout).click()

    def type(self, locator, text: str, clear: bool = True):
        element = self.wait_visible(locator)
        if clear:
            element.clear()
        element.send_keys(text)

    def get_text(self, locator, timeout: int | None = None) -> str:
        return self.wait_visible(locator, timeout).text.strip()

    def hover(self, target, timeout: int | None = None):
        element = self.wait_visible(target, timeout) if isinstance(target, tuple) else target
        ActionChains(self.driver).move_to_element(element).perform()
        return element

