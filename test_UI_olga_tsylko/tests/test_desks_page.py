import allure


@allure.feature('Product category page')
@allure.story('Select Legs checkboxes')
@allure.title('Validate that Legs checkboxes can be selected')
def test_legs_checkbox(desks_page):
    desks_page.open_page()
    desks_page.click_legs_checkbox(0, 'attrib=1-1')


@allure.feature('Product category page')
@allure.story('Sorting')
@allure.title('Validate sorting')
def test_sort_by(desks_page):
    desks_page.open_page()
    desks_page.sort_by_value('Price - High to Low', 'order=list_price+desc')


@allure.feature('Product category page')
@allure.story('Select a category')
@allure.title('Validate that category can be selected')
def test_categories_menu(desks_page):
    desks_page.open_page()
    desks_page.check_categories_menu()
    desks_page.click_categories_menu('Furnitures', 'furnitures')
