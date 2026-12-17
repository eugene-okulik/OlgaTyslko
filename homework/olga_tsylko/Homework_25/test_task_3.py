import pytest

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


@pytest.fixture()
def driver():
    chrome_driver = webdriver.Chrome()
    chrome_driver.maximize_window()
    return chrome_driver


def test_select_language(driver):
    driver.get("https://www.qa-practice.com/elements/select/single_select")
    dropDown_field = driver.find_element(By.ID, "id_choose_language")
    dropDown_field.click()
    language_list = driver.find_elements(By.CSS_SELECTOR, "#id_choose_language > option")
    language_list[1].click()
    dropDown_field.click()
    submit = driver.find_element(By.ID, "submit-id-submit")
    submit.click()
    result_text = driver.find_element(By.ID, "result-text")
    assert result_text.text == 'Python'


def test_start_button(driver):
    driver.get("https://the-internet.herokuapp.com/dynamic_loading/2")
    start_button = driver.find_element(By.TAG_NAME, "button")
    start_button.click()
    data = 'Hello World!'
    WebDriverWait(driver, 6).until(EC.text_to_be_present_in_element((By.ID, "finish"), data))
