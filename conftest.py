import pytest
from playwright.sync_api import Page


@pytest.fixture(scope="session")
def base_url():
    return "https://automationexercise.com/"


@pytest.fixture
def setup_page(page: Page, base_url):
    page.goto(base_url, wait_until="networkidle")
    consent_button = page.get_by_role("button", name="İzin ver")
    if consent_button.is_visible():
        consent_button.click()

    return page
