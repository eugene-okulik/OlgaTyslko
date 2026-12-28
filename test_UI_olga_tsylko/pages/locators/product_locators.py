from selenium.webdriver.common.by import By

add_to_cart_button_loc = (By.ID, 'add_to_cart')
product_img_loc = (By.CLASS_NAME, 'product_detail_img')
product_title_loc = (By.CSS_SELECTOR, '[itemprop = "name"]')
product_price_loc = (By.CLASS_NAME, 'oe_currency_value')
product_qty_icon_loc = (By.XPATH, '//sup[normalize-space(.) = "1"]')