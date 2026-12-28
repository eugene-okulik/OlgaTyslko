import allure

from pages.base_page import BasePage
from pages.locators import desks_locators as loc


class DesksPage(BasePage):
    page_url = '/shop/category/desks-1'

    @allure.step('Click legs checkbox')
    def click_legs_checkbox(self, item, expected_attrib='attrib='):
        self.wait_visible(loc.price_range_loc)
        checkbox = self.find_all(loc.legs_checkboxes_loc)[item]
        checkbox.click()
        self.check_url_contains(expected_attrib)

    @allure.step('Validate Categories menu is correct')
    def check_categories_menu(self):
        menu_items = self.find_all(loc.categories_menu_loc)
        assert len(menu_items) == 2

    @allure.step('Sorting by value')
    def sort_by_value(self, value, expected_attrib='order='):
        self.select_dropdown_option(value, loc.sort_by_toggle_loc, expected_attrib)

    @allure.step('Select a Category')
    def click_categories_menu(self, value, expected_attrib=None):
        self.select_dropdown_option(value, loc.categories_toggle_loc, expected_attrib, hover=True)
