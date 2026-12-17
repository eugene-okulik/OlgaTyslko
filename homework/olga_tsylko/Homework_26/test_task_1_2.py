import pytest

from selenium import webdriver
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


@pytest.fixture()
def driver():
    options = Options()
    options.add_argument("--unsafely-treat-insecure-origin-as-secure=http://testshop.qa-practice.com")
    chrome_driver = webdriver.Chrome(options=options)
    chrome_driver.maximize_window()
    return chrome_driver


def test_add_product_to_cart(driver):
    wait = WebDriverWait(driver, 6)
    driver.get("http://testshop.qa-practice.com/")

    product = wait.until(
        EC.element_to_be_clickable((By.XPATH, '//*[text() = "Customizable Desk"]'))
    )
    ActionChains(driver).key_down(Keys.CONTROL).click(product).key_up(
        Keys.CONTROL
    ).perform()

    tabs = driver.window_handles
    driver.switch_to.window(tabs[1])

    add_button = wait.until(EC.element_to_be_clickable((By.ID, "add_to_cart")))
    add_button.click()

    continue_button = wait.until(
        EC.element_to_be_clickable(
            (By.XPATH, '//*[text() = "Continue Shopping"]')
        )
    )
    continue_button.click()
    wait.until(EC.invisibility_of_element(continue_button))

    wait.until(
        EC.visibility_of_element_located(
            (By.XPATH, '//sup[normalize-space(.) = "1"]')
        )
    )

    driver.close()
    driver.switch_to.window(tabs[0])

    driver.refresh()

    qty_icon = wait.until(
        EC.visibility_of_element_located(
            (By.XPATH, '//sup[normalize-space(.) = "1"]')
        )
    )
    cart_link = qty_icon.find_element(By.XPATH, "./ancestor::a[1]")
    cart_link.click()

    expected_name = "Customizable Desk"
    added_product = wait.until(
        EC.visibility_of_element_located(
            (By.XPATH, f'//a[contains(normalize-space(.), "{expected_name}")]')
        )
    )
    assert expected_name in added_product.text, (
        f"Expected: '{expected_name}', Actual: '{added_product.text}'"
    )


def test_product_hover(driver):
    wait = WebDriverWait(driver, 6)
    driver.get("http://testshop.qa-practice.com/")
    expected_name = "Customizable Desk"
    product = wait.until(EC.visibility_of_element_located((
        By.XPATH,
        f'//form[.//*[normalize-space(.) = "{expected_name}"]]'
    ))
    )
    ActionChains(driver).move_to_element(product).perform()
    cart_link = wait.until(EC.element_to_be_clickable((
        By.XPATH,
        f'//form[.//*[normalize-space(.) = "{expected_name}"]]'
        '//*[@name="product_id"]/following::a[1]',
    ))
    )
    cart_link.click()
    modal = wait.until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, ".modal.show"))
    )

    assert expected_name in modal.text, (
        f"Expected: '{expected_name}', Actual: '{modal.text}'"
    )
