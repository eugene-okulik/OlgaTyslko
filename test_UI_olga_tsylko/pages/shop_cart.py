import allure
from playwright.sync_api import expect
from test_UI_olga_tsylko.pages.base_page import BasePage
from test_UI_olga_tsylko.pages.locators import cart_locators as loc


class ShopCart(BasePage):
    page_url = '/shop/cart'

    @allure.step('Check cart page header')
    def check_cart_page_header(self, title):
        cart_page_header = self.page.locator(loc.cart_page_header_loc)
        expect(cart_page_header).to_have_text(title)

    @allure.step('Check cart empty message')
    def check_cart_empty_mess(self, text):
        cart_message = self.page.locator(loc.cart_page_empty_loc)
        expect(cart_message).to_have_text(text)

    @allure.step('Check correct product is added in the cart')
    def check_product_in_cart(self, expected_product: str):
        product = self.page.locator(loc.cart_product_title_loc)
        expect(product).to_have_text(expected_product)

    @allure.step('Check the price of the added product')
    def check_cart_price(self, expected_price: str):
        price_in_el = self.page.locator(loc.cart_product_price_loc)
        expect(price_in_el).to_have_text(expected_price)

    @allure.step('Check plus quantity button is displayed')
    def click_plus_qty_button(self):
        plus = self.find(loc.cart_add_qty_loc)
        plus.click()

    @allure.step('Check product quantity is correctly displayed')
    def check_product_qty(self, expected_qty: str):
        qty_input = self.page.locator(loc.product_qty_input_loc)
        expect(qty_input).to_have_value(str(expected_qty))

    @allure.step('Click minus quantity button')
    def click_minus_qty_button(self):
        minus = self.find(loc.cart_minus_qty_loc)
        minus.click()

    @allure.step('Clear the cart')
    def clear_cart(self):
        buttons = self.page.locator(loc.remove_product_loc)
        while buttons.count() > 0:
            current_count = buttons.count()
            buttons.first.click()
            expect(buttons).to_have_count(current_count - 1)
        expect(self.page.locator(loc.cart_page_empty_loc)).to_be_visible()
