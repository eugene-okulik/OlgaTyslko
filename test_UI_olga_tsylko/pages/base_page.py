import re
from playwright.sync_api import Page, Locator, expect
from test_UI_olga_tsylko.pages.locators import base_locators as base_loc


class BasePage:
    base_url = "http://testshop.qa-practice.com"
    page_url = None

    def __init__(self, page: Page):
        self.page = page

    def open_page(self):
        if self.page_url:
            self.page.goto(f'{self.base_url}{self.page_url}')
        else:
            raise NotImplementedError('Page can not be opened for this page class')

    def find(self, locator: str) -> Locator:
        return self.page.locator(locator)

    def find_all(self, locator: str) -> list[Locator]:
        loc = self.page.locator(locator)
        loc.first.wait_for()
        return loc.all()

    def check_url_contains(self, part: str, timeout: int = 5000):
        expect(self.page).to_have_url(
            re.compile(re.escape(part)),
            timeout=timeout
        )

    def select_dropdown_option(
            self,
            value: str,
            toggle_locator: str | None = None,
            expected_url_part: str | None = None,
            hover: bool = False,
    ):
        if toggle_locator:
            toggle = self.page.locator(toggle_locator)
            toggle.hover() if hover else toggle.click()

        self.page.locator(base_loc.dropdown_option_loc(value)).locator("visible=true").click()
        if expected_url_part:
            self.check_url_contains(expected_url_part)
