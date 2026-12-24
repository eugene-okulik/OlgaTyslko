from playwright.sync_api import Page, expect


def test_login_page(page: Page):
    page.goto('https://the-internet.herokuapp.com/')
    page.get_by_role('link', name='Form Authentication').click()
    page.get_by_role("textbox", name="Username").fill('tomsmith')
    page.get_by_role("textbox", name="Password").fill('SuperSecretPassword!')
    page.get_by_role("button", name="Login").click()


def test_fill_the_form(page: Page):
    page.goto('https://demoqa.com/automation-practice-form')
    page.get_by_placeholder('First Name').fill('Tom')
    page.get_by_placeholder('Last Name').fill('Fill')
    page.get_by_placeholder('name@example.com').fill('test_email@test.com')
    page.get_by_text("Male", exact=True).click()
    page.get_by_placeholder("Mobile Number").fill('1234567890')
    page.locator('#dateOfBirthInput').click()
    page.locator('.react-datepicker__year-select').select_option('2005')
    page.locator('.react-datepicker__month-select').select_option('May')
    page.locator('.react-datepicker__day--010:not(.react-datepicker__day--outside-month)').click()
    subjects = page.locator('#subjectsInput')
    subjects.press_sequentially('English')
    page.locator('#react-select-2-option-0').click()
    page.get_by_text("Sports", exact=True).click()
    page.get_by_placeholder('Current Address').fill('Test Address')
    page.locator("#state").click()
    page.get_by_text("NCR", exact=True).click()
    page.locator("#city").click()
    page.get_by_text("Gurgaon", exact=True).click()
    page.locator("#submit").click()
