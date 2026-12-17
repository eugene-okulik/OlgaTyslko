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


def test_simple_text(driver):
    data = 'Test'
    driver.get("https://www.qa-practice.com/elements/input/simple")
    text_string = driver.find_element(By.ID, "id_text_string")
    text_string.send_keys(data)
    text_string.submit()
    result_element = WebDriverWait(driver, 5).until(
        EC.visibility_of_element_located((By.ID, "result-text"))
    )
    assert result_element.text == data
    print(result_element.text)


def test_more_than_one_word(driver):
    data = 'Test Python'
    driver.get("https://www.qa-practice.com/elements/input/simple")
    text_string = driver.find_element(By.ID, "id_text_string")
    text_string.send_keys(data)
    text_string.submit()
    result_element = WebDriverWait(driver, 5).until(
        EC.visibility_of_element_located((By.ID, "result-text"))
    )
    assert result_element.text == data
    print(result_element.text)
