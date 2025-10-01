from playwright.sync_api import Page, expect


def test_tc01_homepage_smoke(setup_page: Page, base_url):
    setup_page.goto(base_url, wait_until="networkidle")

    expect(setup_page.locator("a[href='/products']")).to_be_visible()
    expect(setup_page.locator("(//a[@href='/view_cart'])[1]")).to_be_visible()
    expect(setup_page.locator('a[href="/login"]')).to_be_visible()

    assert "Automation Exercise" in setup_page.title()

    expect(setup_page.locator("text='Add to cart'").nth(0)).to_be_visible()