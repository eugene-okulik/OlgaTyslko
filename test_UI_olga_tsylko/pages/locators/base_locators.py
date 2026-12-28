from selenium.webdriver.common.by import By


def dropdown_option_loc(value):
    return (By.XPATH, f'//a[normalize-space()="{value}"]')