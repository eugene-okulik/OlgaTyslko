import requests
import pytest


@pytest.fixture(scope="session", autouse=True)
def before_after_session():
    print("\nStart testing")
    yield
    print("\nTesting completed")


@pytest.fixture(autouse=True)
def print_before_after():
    print('\nbefore test')
    yield
    print('after test')


@pytest.fixture
def new_object_id():
    body = {
        "name": "Test object 1",
        "data": {'color': 'blue', 'size': 'medium'}
    }
    headers = {'Content-Type': 'application/json'}
    response = requests.post(
        'http://objapi.course.qa-practice.com/object',
        json=body,
        headers=headers
    )
    object_id = response.json()['id']
    yield object_id
    print('deleting the object')
    requests.delete(f'http://objapi.course.qa-practice.com/object/{object_id}')


@pytest.fixture()
def delete_after_test():
    created_ids = []
    yield created_ids
    for obj_id in created_ids:
        requests.delete(f'http://objapi.course.qa-practice.com/object/{obj_id}')


@pytest.mark.medium
def test_get_one_object(new_object_id):
    response = requests.get(f'http://objapi.course.qa-practice.com/object/{new_object_id}').json()
    assert response['id'] == new_object_id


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
]
                         )
def test_post_an_object(body, delete_after_test):
    headers = {'Content-Type': 'application/json'}
    response = requests.post(
        'http://objapi.course.qa-practice.com/object',
        json=body,
        headers=headers
    )
    obj_data = response.json()
    if 'id' in obj_data:
        delete_after_test.append(obj_data['id'])
    assert response.status_code == 200, 'Status code is incorrect'
    assert 'id' in obj_data, 'Id is missing'
    assert isinstance(obj_data['id'], int), 'Id is not an integer'
    assert obj_data['name'] == body['name'], 'Name is incorrect'
    assert obj_data['data'] == body['data'], 'Data is incorrect'


@pytest.mark.critical
def test_put_an_object(new_object_id):
    body = {
        "name": "Test object 3",
        "data": {'color': 'yellow', 'size': 'small'}
    }
    headers = {'Content-Type': 'application/json'}
    response = requests.put(
        f'http://objapi.course.qa-practice.com/object/{new_object_id}',
        json=body,
        headers=headers
    )
    obj_data = response.json()
    assert response.status_code == 200, 'Status code is incorrect'
    assert obj_data["name"] == "Test object 3", 'Name is incorrect'
    assert obj_data['data'] == {'color': 'yellow', 'size': 'small'}, 'Data is incorrect'


def test_patch_a_name(new_object_id):
    body = {
        "name": "Test object 4"
    }
    headers = {'Content-Type': 'application/json'}
    response = requests.patch(
        f'http://objapi.course.qa-practice.com/object/{new_object_id}',
        json=body,
        headers=headers
    )
    obj_data = response.json()
    assert response.status_code == 200, 'Status code is incorrect'
    assert obj_data["name"] == "Test object 4", 'Name is incorrect'
    assert obj_data['data'] == {'color': 'blue', 'size': 'medium'}, 'Data is incorrect'


def test_patch_data(new_object_id):
    body = {
        "data": {'color': 'grey', 'size': 'large'}
    }
    headers = {'Content-Type': 'application/json'}
    response = requests.patch(
        f'http://objapi.course.qa-practice.com/object/{new_object_id}',
        json=body,
        headers=headers
    )
    obj_data = response.json()
    assert response.status_code == 200, 'Status code is incorrect'
    assert obj_data["name"] == "Test object 1", 'Name is incorrect'
    assert obj_data['data'] == {'color': 'grey', 'size': 'large'}, 'Data is incorrect'


def test_delete_an_object(new_object_id):
    response = requests.delete(f'http://objapi.course.qa-practice.com/object/{new_object_id}')
    assert response.status_code == 200, 'Status code is incorrect'
    assert response.text == f'Object with id {new_object_id} successfully deleted', 'Message is incorrect'

    response = requests.get(f'http://objapi.course.qa-practice.com/object/{new_object_id}')
    assert response.status_code == 404, 'Status code is not 404 after deletion'
