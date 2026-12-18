from playwright.sync_api import Playwright
import pytest


@pytest.fixture(scope="function")
def api(playwright:Playwright, base_url):
    request = playwright.request.new_context(base_url=base_url)

    yield request
    request.dispose() 