import allure


@allure.feature('Shop cart')
@allure.story('Blank cart')
@allure.title('Validation of message')
def test_empty_cart_page_elements(cart_page):
    cart_page.open_page()
    cart_page.check_cart_page_header('Order overview')
    cart_page.check_cart_empty_mess('Your cart is empty!')


@allure.feature('Shop cart')
@allure.story('Cart with product')
@allure.title('Validation of product price and quantity')
def test_cart_with_product(cart_with_product):
    cart_with_product.check_product_in_cart('Office Design Software')
    cart_with_product.check_cart_price('280.00')
    cart_with_product.click_plus_qty_button()
    cart_with_product.check_product_qty('2')
    cart_with_product.check_cart_price('560.00')


@allure.feature('Shop cart')
@allure.story('Cart with product')
@allure.title('Validation of deleting of product from the cart')
def test_delete_product_from_cart(cart_with_product):
    cart_with_product.check_product_in_cart('Office Design Software')
    cart_with_product.click_minus_qty_button()
    cart_with_product.check_cart_empty_mess('Your cart is empty!')
