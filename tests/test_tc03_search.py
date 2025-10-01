from playwright.sync_api import Page, expect


def test_tc03_search(setup_page: Page, base_url):

    setup_page.click("a[href='/products']")

    search_bar = setup_page.get_by_placeholder("Search Product")
    search_bar.fill("blue top")
    setup_page.locator('#submit_search').first.click()
