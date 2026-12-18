from playwright.sync_api import Page, TimeoutError
import pytest


@pytest.fixture(scope='function')
def setup(page: Page, base_url):
    page.goto(base_url)
    
    try:
        page.get_by_role("button", name="Autoriser", exact=True).click(timeout=5000)
    except TimeoutError:
        pass
    return page
    

