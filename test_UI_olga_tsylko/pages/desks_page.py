import allure
from playwright.sync_api import expect
from test_UI_olga_tsylko.pages.base_page import BasePage
from test_UI_olga_tsylko.pages.locators import desks_locators as loc


class DesksPage(BasePage):
    page_url = '/shop/category/desks-1'

    @allure.step('Click legs checkbox')
    def click_legs_checkbox(self, item: int, expected_attrib: str = 'attrib='):
        expect(self.find(loc.price_range_loc).first).to_be_visible()
        self.find(loc.legs_checkboxes_loc).nth(item).click()
        self.check_url_contains(expected_attrib)

    @allure.step('Validate Categories menu is correct')
    def check_categories_menu(self):
        expect(self.find(loc.categories_menu_loc)).to_have_count(2)

    @allure.step('Sorting by value')
    def sort_by_value(self, value: str, expected_attrib: str = 'order='):
        self.select_dropdown_option(value, loc.sort_by_toggle_loc, expected_attrib)

    @allure.step('Select a Category')
    def click_categories_menu(self, value, expected_attrib=None):
        self.select_dropdown_option(value, loc.categories_toggle_loc, expected_attrib, hover=True)
