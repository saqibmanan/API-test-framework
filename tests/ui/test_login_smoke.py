import pytest
from src.ui.pages.login_page import LoginPage
from src.utils.config import cfg

pytestmark = [pytest.mark.ui, pytest.mark.smoke]

def test_login_smoke(driver):
    # This is a template; your app must provide /login.
    # Test is skipped if UI_BASE_URL is not set.
    page = LoginPage(driver)
    page.open(cfg.ui_base_url)
    # Replace with real credentials in CI secrets or .env (not committed).
    page.login("dummy_user", "dummy_password")
    # Add your own assertion based on your app, e.g., URL contains /dashboard or avatar is visible.
    assert driver.current_url is not None
