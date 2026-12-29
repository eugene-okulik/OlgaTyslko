import allure
from playwright.sync_api import expect
from test_UI_olga_tsylko.pages.base_page import BasePage
from test_UI_olga_tsylko.pages.shop_cart import ShopCart
from test_UI_olga_tsylko.pages.locators import product_locators as loc


class ProductPage(BasePage):
    page_url = '/shop/furn-9999-office-design-software-7?category=9'

    @allure.step('Check that product image is displayed')
    def check_product_img(self, text):
        product_img = self.page.locator(loc.product_img_loc)
        expect(product_img).to_be_visible()
        expect(product_img).to_have_attribute("alt", text)

    @allure.step('Check that add to cart button is displayed')
    def check_add_to_cart_button(self):
        add_to_cart_button = self.find(loc.add_to_cart_button_loc)
        expect(add_to_cart_button).to_be_enabled()

    @allure.step('Check that product title is displayed in the cart')
    def check_product_title(self, text):
        product_title = self.find(loc.product_title_loc)
        expect(product_title).to_have_text(text)

    @allure.step('Check that product price is displayed in the cart')
    def check_product_price(self, expected_price: str):
        product_price = self.find(loc.product_price_loc)
        expect(product_price).to_have_text(expected_price)

    @allure.step('Add product to cart')
    def add_product_to_cart(self):
        self.page.locator(loc.add_to_cart_button_loc).click()

    @allure.step('Check product quantity icon')
    def check_qty_icon_appears(self):
        icon = self.page.locator(loc.product_qty_icon_loc).first
        expect(icon).to_be_visible()

    @allure.step('Click on cart icon with qty')
    def click_cart_with_qty_icon(self):
        qty_icon = self.find(loc.product_qty_icon_loc).first
        qty_icon.click()
        self.check_url_contains('/shop/cart')
        return ShopCart(self.page)
