from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from pages.locators import base_locators as base_loc


class BasePage:
    base_url = "http://testshop.qa-practice.com"
    page_url = None

    def __init__(self, driver):
        self.driver = driver

    def open_page(self):
        if self.page_url:
            self.driver.get(f'{self.base_url}{self.page_url}')
        else:
            raise NotImplementedError('Page can not be opened for this page class')

    def find(self, locator):
        return self.driver.find_element(*locator)

    def find_all(self, locator):
        return self.driver.find_elements(*locator)

    def check_url_contains(self, part, timeout=5):
        WebDriverWait(self.driver, timeout).until(
            EC.url_contains(part),
            message=f"Expect {part!r} URL, but remained on  {self.driver.current_url}"
        )

    def wait_visible(self, locator, timeout=5):
        return WebDriverWait(self.driver, timeout).until(
            EC.visibility_of_element_located(locator)
        )

    def wait_clickable(self, target, timeout=5):
        return WebDriverWait(self.driver, timeout).until(
            EC.element_to_be_clickable(target)
        )

    def select_dropdown_option(
            self,
            value,
            toggle_locator=None,
            expected_url_part=None,
            hover=False,
    ):
        if toggle_locator:
            toggle = self.wait_clickable(toggle_locator)
            ActionChains(self.driver).move_to_element(toggle).perform() if hover else toggle.click()

        self.wait_clickable(base_loc.dropdown_option_loc(value)).click()
        if expected_url_part:
            self.check_url_contains(expected_url_part)

    def wait_text_in_element(self, locator, text, timeout=5):
        return WebDriverWait(self.driver, timeout).until(
            EC.text_to_be_present_in_element(locator, text),
            message=f"Value {text!r} is not present in {locator}",
        )

    def wait_staleness(self, element, timeout=5):
        return WebDriverWait(self.driver, timeout).until(
            EC.staleness_of(element)
        )
