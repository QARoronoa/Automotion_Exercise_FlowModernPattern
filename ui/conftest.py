from playwright.sync_api import Page, TimeoutError
import pytest
import re


@pytest.fixture(scope="function")
def setup(page: Page, base_url):
    page.goto(base_url)

    try:
        page.get_by_role(
            "button", name=re.compile(r"^(Autoriser|Consent)$")).click(timeout=5000)
    except TimeoutError:
        pass

    return page