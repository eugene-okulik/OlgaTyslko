import re
from playwright.sync_api import Page, expect, Route


def test_change_response(page: Page):
    def handle_route(route: Route):
        response = route.fetch()
        text = response.text().replace('\\u00a0', ' ').replace('\u00a0', ' ')
        body = re.sub(r'iPhone 18 Pro(?! Max)', 'яблокофон 18 про', text)
        route.fulfill(response=response, body=body)

    page.route('**/step0_iphone/digitalmat*', handle_route)
    page.goto('https://www.apple.com/shop/buy-iphone')
    page.get_by_role("heading", name="iPhone 18 Pro & iPhone 18 Pro Max").click()
    title = page.locator('[data-autom="DigitalMat-overlay-header-1-0"]')
    expect(title).to_have_text('яблокофон 18 про', timeout=7000)
