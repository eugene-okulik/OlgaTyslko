import allure
from pages.base_page import BasePage
from pages.locators import cart_locators as loc


class ShopCart(BasePage):
    page_url = '/shop/cart'

    @allure.step('Check cart page header')
    def check_cart_page_header(self, title):
        cart_page_header = self.wait_visible(loc.cart_page_header_loc)
        assert cart_page_header.text == title

    @allure.step('Check cart empty message')
    def check_cart_empty_mess(self, text):
        cart_message = self.wait_visible(loc.cart_page_empty_loc)
        assert cart_message.text == text

    @allure.step('Check correct product is added in the cart')
    def check_product_in_cart(self, expected_product):
        product = self.wait_visible(loc.cart_product_title_loc)
        actual_res = product.text.strip()
        assert actual_res == expected_product, (
            f"Expected {expected_product!r}, Actual {actual_res!r}"
        )

    @allure.step('Check the price of the added product')
    def check_cart_price(self, expected_price: str):
        self.wait_text_in_element(loc.cart_product_price_loc, expected_price)
        actual_price = self.find(loc.cart_product_price_loc).text.strip()
        assert actual_price == expected_price, (
            f"Expected price {expected_price!r}, Actual {actual_price!r}"
        )

    @allure.step('Check plus quantity button is displayed')
    def click_plus_qty_button(self):
        plus = self.find(loc.cart_add_qty_loc)
        plus.click()

    @allure.step('Check product quantity is correctly displayed')
    def check_product_qty(self, expected_qty):
        qty_input = self.wait_visible(loc.product_qty_input_loc)
        actual_qty = qty_input.get_property("value")
        assert actual_qty == str(expected_qty), (
            f"Expected quantity {expected_qty!r}, Actual {actual_qty!r}"
        )

    @allure.step('Click minus quantity button')
    def click_minus_qty_button(self):
        minus = self.find(loc.cart_minus_qty_loc)
        minus.click()

    @allure.step('Clear the cart')
    def clear_cart(self):
        while True:
            buttons = self.find_all(loc.remove_product_loc)
            if not buttons:
                break
            first_button = buttons[0]
            first_button.click()
            self.wait_staleness(first_button)
        self.wait_visible(loc.cart_page_empty_loc)
