from playwright.sync_api import expect, Page


def test_tc02_productList(setup_page: Page, base_url):
    setup_page.goto(base_url, wait_until="networkidle")

    consent_button = setup_page.get_by_role("button", name="İzin ver")
    if consent_button.is_visible():
        consent_button.click()

    # navigate to products
    setup_page.click("a[href='/products']")
    setup_page.locator('text="All Products"').is_visible()

    #click 1st product details
    setup_page.click("a[href='/product_details/1']")
    expect(setup_page.locator('text="Blue Top"')).to_be_visible()



