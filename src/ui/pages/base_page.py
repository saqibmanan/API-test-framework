from __future__ import annotations
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class BasePage:
    def __init__(self, driver: WebDriver, timeout: int = 10):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def click(self, locator: tuple[str, str]):
        el = self.wait.until(EC.element_to_be_clickable(locator))
        el.click()

    def type(self, locator: tuple[str, str], text: str, clear: bool = True):
        el = self.wait.until(EC.visibility_of_element_located(locator))
        if clear:
            el.clear()
        el.send_keys(text)

    def text_of(self, locator: tuple[str, str]) -> str:
        el = self.wait.until(EC.visibility_of_element_located(locator))
        return el.text
