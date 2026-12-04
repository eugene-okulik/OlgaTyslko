import requests
import pytest
import allure


@allure.feature('Objects')
@allure.story('Get an object')
@allure.title('Получение обьекта')
@pytest.mark.medium
def test_get_one_object(new_object_id):
    with allure.step(f'Run Get request to get an object with id {new_object_id}'):
        response = requests.get(f'http://objapi.course.qa-practice.com/object/{new_object_id}').json()
    with allure.step(f'Validation that response id is {new_object_id}'):
        assert response['id'] == new_object_id


@allure.feature('Manipulation of Objects')
@allure.story('Post an object')
@allure.title('Создание обьектов')
@pytest.mark.parametrize('body', [
    {
        "name": "Test object 2",
        "data": {'color': 'white', 'size': 'medium'}
    },
    {
        "name": "Test",
        "data": {'color': 'black', 'size': 'big'}
    },
    {
        "name": "new Test",
        "data": {'color': 'red', 'size': 'small'}
    }
])
def test_post_an_object(body, delete_after_test):
    with allure.step('Prepare post request data'):
        headers = {'Content-Type': 'application/json'}
    with allure.step('Run Post request to create an object'):
        response = requests.post(
            'http://objapi.course.qa-practice.com/object',
            json=body,
            headers=headers
        )
    obj_data = response.json()
    with allure.step('Add an object to the pool for deletion'):
        if 'id' in obj_data:
            delete_after_test.append(obj_data['id'])
    with allure.step('Check response status code 200'):
        assert response.status_code == 200, 'Status code is incorrect'
    with allure.step('Validation of response id'):
        assert 'id' in obj_data, 'Id is missing'
        assert isinstance(obj_data['id'], int), 'Id is not an integer'
    with allure.step('Check the response body'):
        assert obj_data['name'] == body['name'], 'Name is incorrect'
        assert obj_data['data'] == body['data'], 'Data is incorrect'


@allure.feature('Objects')
@allure.story('Put an object')
@allure.title('Измение обьектов')
@pytest.mark.critical
def test_put_an_object(new_object_id):
    with allure.step('Prepare put request data'):
        body = {
            "name": "Test object 3",
            "data": {'color': 'yellow', 'size': 'small'}
        }
        headers = {'Content-Type': 'application/json'}
    with allure.step(f'Run Put request to update an object with id {new_object_id}'):
        response = requests.put(
            f'http://objapi.course.qa-practice.com/object/{new_object_id}',
            json=body,
            headers=headers
        )
    obj_data = response.json()
    with allure.step('Check response status code 200'):
        assert response.status_code == 200, 'Status code is incorrect'
    with allure.step('Check the response body'):
        assert obj_data["name"] == "Test object 3", 'Name is incorrect'
        assert obj_data['data'] == {'color': 'yellow', 'size': 'small'}, 'Data is incorrect'


@allure.feature('Objects')
@allure.story('Patch object name')
@allure.title('Частичное измение имени обьекта')
def test_patch_a_name(new_object_id):
    with allure.step('Prepare put request data'):
        body = {
            "name": "Test object 4"
        }
        headers = {'Content-Type': 'application/json'}
    with allure.step('Run Patch request to update an object name'):
        response = requests.patch(
            f'http://objapi.course.qa-practice.com/object/{new_object_id}',
            json=body,
            headers=headers
        )
    obj_data = response.json()
    with allure.step('Check response status code 200'):
        assert response.status_code == 200, 'Status code is incorrect'
    with allure.step('Check the response body'):
        assert obj_data["name"] == "Test object 4", 'Name is incorrect'
        assert obj_data['data'] == {'color': 'blue', 'size': 'medium'}, 'Data is incorrect'


@allure.feature('Objects')
@allure.story('Patch object data')
@allure.title('Частичное измение данных обьекта')
def test_patch_data(new_object_id):
    with allure.step('Prepare put request data'):
        body = {
            "data": {'color': 'grey', 'size': 'large'}
        }
        headers = {'Content-Type': 'application/json'}
    with allure.step('Run Patch request to update an object data'):
        response = requests.patch(
            f'http://objapi.course.qa-practice.com/object/{new_object_id}',
            json=body,
            headers=headers
        )
    obj_data = response.json()
    with allure.step('Check response status code 200'):
        assert response.status_code == 200, 'Status code is incorrect'
    with allure.step('Check the response body'):
        assert obj_data["name"] == "Test object 1", 'Name is incorrect'
        assert obj_data['data'] == {'color': 'grey', 'size': 'large'}, 'Data is incorrect'


@allure.feature('Objects')
@allure.story('Delete an object')
@allure.title('Удаление обьектов')
def test_delete_an_object(new_object_id):
    with allure.step(f'Run Delete request for an object with id {new_object_id}'):
        response = requests.delete(f'http://objapi.course.qa-practice.com/object/{new_object_id}')
    with allure.step('Check the response status code 200'):
        assert response.status_code == 200, 'Status code is incorrect'
    with allure.step('Check the response message'):
        assert response.text == f'Object with id {new_object_id} successfully deleted', 'Message is incorrect'
    with allure.step(f'Run Get request to validate that the object with id {new_object_id} deleted'):
        response = requests.get(f'http://objapi.course.qa-practice.com/object/{new_object_id}')
    with allure.step('Check response status code 404'):
        assert response.status_code == 404, 'Status code is not 404 after deletion'
