import pytest

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support import expected_conditions as EC


def select_date(driver, day: str, month: str, year: str):
    driver.find_element(By.ID, "dateOfBirthInput").click()
    year_select = WebDriverWait(driver, 5).until(
        EC.presence_of_element_located((By.CLASS_NAME, "react-datepicker__year-select"))
    )
    Select(year_select).select_by_visible_text(year)
    month_select = driver.find_element(By.CLASS_NAME, "react-datepicker__month-select")
    Select(month_select).select_by_visible_text(month)
    day_xpath = (
        "//div[contains(@class, 'react-datepicker__day') "
        "and not(contains(@class, 'outside-month')) "
        f"and text()='{day}']"
    )
    driver.find_element(By.XPATH, day_xpath).click()


@pytest.fixture()
def driver():
    chrome_driver = webdriver.Chrome()
    return chrome_driver


def test_form(driver):
    driver.get("https://demoqa.com/automation-practice-form")
    first_name = driver.find_element(By.ID, "firstName")
    last_name = driver.find_element(By.ID, "lastName")
    user_email = driver.find_element(By.ID, "userEmail")
    gender_list = driver.find_elements(By.NAME, "gender")
    mobile = driver.find_element(By.ID, "userNumber")
    subject_input = driver.find_element(By.ID, "subjectsInput")
    hobbies_list = driver.find_elements(By.CSS_SELECTOR, '[type="checkbox"]')
    current_address = driver.find_element(By.ID, "currentAddress")
    state = driver.find_element(By.ID, "react-select-3-input")
    city = driver.find_element(By.ID, "react-select-4-input")
    submit = driver.find_element(By.ID, "submit")

    first_name.send_keys("Mariya")
    last_name.send_keys("Nikolaeva")
    user_email.send_keys("test_email@test.com")
    gender_list[1].click()
    mobile.send_keys('1234567890')
    select_date(driver, "15", "May", "1995")
    subject_input.send_keys("Maths")
    WebDriverWait(driver, 5).until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, "[id^='react-select-2-option-']"))
    ).click()
    hobbies_list[0].click()
    current_address.send_keys("Test Address")

    state.click()
    state_options = WebDriverWait(driver, 5).until(
        EC.presence_of_all_elements_located((By.CSS_SELECTOR, '[role="option"]'))
    )
    state_options[1].click()

    city.click()
    city_options = WebDriverWait(driver, 5).until(
        EC.presence_of_all_elements_located((By.CSS_SELECTOR, '[role="option"]')))
    city_options[1].click()

    submit.click()
    table_rows = WebDriverWait(driver, 6).until(
        EC.presence_of_all_elements_located((By.CSS_SELECTOR, ".modal-body tbody tr"))
    )

    print("\nРезультаты отправки формы:")
    for row in table_rows:
        cells = row.find_elements(By.TAG_NAME, "td")
        label = cells[0].text
        value = cells[1].text
        print(f"{label}: {value}")
