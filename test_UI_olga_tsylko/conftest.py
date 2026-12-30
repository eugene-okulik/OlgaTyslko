import pytest
from playwright.sync_api import Page
from test_UI_olga_tsylko.pages.desks_page import DesksPage
from test_UI_olga_tsylko.pages.product_page import ProductPage
from test_UI_olga_tsylko.pages.shop_cart import ShopCart


@pytest.fixture
def product_page(page: Page):
    return ProductPage(page)


@pytest.fixture
def desks_page(page: Page):
    return DesksPage(page)


@pytest.fixture
def cart_page(page: Page):
    return ShopCart(page)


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
