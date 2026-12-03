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
