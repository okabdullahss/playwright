from playwright.sync_api import Page, expect


def test_tc04_add_to_cart(setup_page: Page, base_url):
    setup_page.click("a[href='/products']")
    setup_page.locator('//a[@data-product-id=1]').first.click()
    added_to_cart = setup_page.locator("//p[@class='text-center']").first

    expect(added_to_cart).to_have_text("Your product has been added to cart.")
