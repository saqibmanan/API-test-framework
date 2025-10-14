from __future__ import annotations
from selenium.webdriver.common.by import By
from .base_page import BasePage

class LoginPage(BasePage):
    # Isolated locators
    USERNAME = (By.CSS_SELECTOR, "input[name='username'], input#username")
    PASSWORD = (By.CSS_SELECTOR, "input[name='password'], input#password")
    SUBMIT   = (By.CSS_SELECTOR, "button[type='submit'], button#login, .btn-login")

    def open(self, base_url: str):
        self.driver.get(base_url.rstrip('/') + "/login")

    def login(self, username: str, password: str):
        self.type(self.USERNAME, username)
        self.type(self.PASSWORD, password)
        self.click(self.SUBMIT)
