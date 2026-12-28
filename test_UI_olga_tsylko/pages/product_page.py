import allure
from pages.base_page import BasePage
from pages.locators import product_locators as loc
from pages.shop_cart import ShopCart


class ProductPage(BasePage):
    page_url = '/shop/furn-9999-office-design-software-7?category=9'

    @allure.step('Check that product image is displayed')
    def check_product_img(self, text):
        product_img = self.wait_visible(loc.product_img_loc)
        assert product_img.get_attribute("alt") == text

    @allure.step('Check that add to cart button is displayed')
    def check_add_to_cart_button(self):
        add_to_cart_button = self.find(loc.add_to_cart_button_loc)
        assert add_to_cart_button.is_enabled()

    @allure.step('Check that product title is displayed in the cart')
    def check_product_title(self, text):
        product_title = self.find(loc.product_title_loc)
        assert product_title.text == text

    @allure.step('Check that product price is displayed in the cart')
    def check_product_price(self, expected_price: str):
        product_price = self.find(loc.product_price_loc)
        assert product_price.text == expected_price

    @allure.step('Add product to cart')
    def add_product_to_cart(self):
        self.wait_clickable(loc.add_to_cart_button_loc).click()

    @allure.step('Check product quantity icon')
    def check_qty_icon_appears(self):
        self.wait_visible(loc.product_qty_icon_loc, timeout=10)

    @allure.step('Click on cart icon with qty')
    def click_cart_with_qty_icon(self):
        qty_icon = self.find(loc.product_qty_icon_loc)
        qty_icon.click()
        self.check_url_contains('/shop/cart')
        return ShopCart(self.driver)
