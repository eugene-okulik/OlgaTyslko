import pytest

from pages.desks_page import DesksPage
from pages.product_page import ProductPage
from pages.shop_cart import ShopCart


@pytest.fixture
def product_page(driver):
    return ProductPage(driver)

@pytest.fixture
def desks_page(driver):
    return DesksPage(driver)

@pytest.fixture
def cart_page(driver):
    return ShopCart(driver)

@pytest.fixture
def clean_cart(cart_page):
    yield
    cart_page.open_page()
    cart_page.clear_cart()

@pytest.fixture
def cart_with_product(product_page, clean_cart):
    product_page.open_page()
    product_page.add_product_to_cart()
    product_page.check_qty_icon_appears()
    return product_page.click_cart_with_qty_icon()