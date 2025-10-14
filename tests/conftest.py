from __future__ import annotations
import os, pytest
from src.utils.config import cfg
from src.api.client import APIClient

@pytest.fixture(scope="session")
def config():
    return cfg

@pytest.fixture(scope="session")
def api_client(config) -> APIClient:
    return APIClient(base_url=config.base_url, timeout=config.timeout)

# Selenium: only setup if UI_BASE_URL present to avoid brittle CI
@pytest.fixture
def driver(config):
    ui_url = config.ui_base_url
    if not ui_url:
        pytest.skip("UI_BASE_URL not set; skipping Selenium tests.")
    from selenium import webdriver
    from selenium.webdriver.chrome.options import Options
    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    driver = webdriver.Chrome(options=options)
    yield driver
    driver.quit()
