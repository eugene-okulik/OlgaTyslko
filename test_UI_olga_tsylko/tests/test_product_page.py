import allure


@allure.feature('Product page')
@allure.story('Product view')
@allure.title('Validation of product page view')
def test_product_page_elements(product_page):
    product_page.open_page()
    product_page.check_product_img('Office Design Software')
    product_page.check_product_title('Office Design Software')
    product_page.check_product_price('280.00')



@allure.feature('Product page')
@allure.story('Product can be added to the cart')
@allure.title('Validation that product can be added to the cart')
def test_add_product_to_cart(product_page, clean_cart):
    product_page.open_page()
    product_page.add_product_to_cart()
    product_page.check_qty_icon_appears()
    shop_cart = product_page.click_cart_with_qty_icon()
    shop_cart.check_product_in_cart('Office Design Software')
