from playwright.sync_api import Page, expect




def test_smoke(setup):
    expect(setup).to_have_title("Automation Exercise")