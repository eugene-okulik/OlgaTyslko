from selenium.webdriver.common.by import By

cart_page_header_loc = (By.CLASS_NAME, 'mb-4')
cart_page_empty_loc = (By.CLASS_NAME, 'alert-info')
cart_product_title_loc = (By.CLASS_NAME, 'd-inline')
cart_product_price_loc = (By.CSS_SELECTOR, '[name="website_sale_cart_line_price"] .oe_currency_value')
cart_add_qty_loc = (By.CSS_SELECTOR, '.js_add_cart_json .fa-plus')
product_qty_input_loc = (By.CSS_SELECTOR, 'input.js_quantity')
cart_minus_qty_loc = (By.CSS_SELECTOR, '.js_add_cart_json .fa-minus')
remove_product_loc = (By.CSS_SELECTOR, 'a.js_delete_product')