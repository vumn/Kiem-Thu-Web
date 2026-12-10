from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class BasePage:
    """Lớp cơ sở cho tất cả Page Object, cung cấp các thao tác Selenium dùng chung."""

    BASE_URL = "https://the-internet.herokuapp.com"

    def __init__(self, driver, timeout: int = 10):
        self.driver = driver
        self.timeout = timeout

    def open(self, path: str):
        self.driver.get(f"{self.BASE_URL}{path}")
        return self

    def wait_visible(self, locator, timeout: int | None = None):
        wait_time = self.timeout if timeout is None else timeout
        return WebDriverWait(self.driver, wait_time).until(
            EC.visibility_of_element_located(locator)
        )

    def wait_all_visible(self, locator, timeout: int | None = None):
        wait_time = self.timeout if timeout is None else timeout
        return WebDriverWait(self.driver, wait_time).until(
            EC.visibility_of_all_elements_located(locator)
        )

    def wait_clickable(self, locator, timeout: int | None = None):
        wait_time = self.timeout if timeout is None else timeout
        return WebDriverWait(self.driver, wait_time).until(
            EC.element_to_be_clickable(locator)
        )

    def wait_url_contains(self, fragment: str, timeout: int | None = None):
        wait_time = self.timeout if timeout is None else timeout
        return WebDriverWait(self.driver, wait_time).until(
            EC.url_contains(fragment)
        )

    def wait_url_to_be(self, url: str, timeout: int | None = None):
        wait_time = self.timeout if timeout is None else timeout
        return WebDriverWait(self.driver, wait_time).until(EC.url_to_be(url))

    def find(self, locator):
        return self.driver.find_element(*locator)

    def find_all(self, locator):
        return self.driver.find_elements(*locator)

    def click(self, locator):
        self.wait_clickable(locator).click()

    def type_text(self, locator, text: str, clear_first: bool = False):
        element = self.wait_visible(locator)
        if clear_first:
            element.clear()
        element.send_keys(text)
        return element

    def hover(self, element):
        ActionChains(self.driver).move_to_element(element).perform()

    @property
    def current_url(self) -> str:
        return self.driver.current_url
