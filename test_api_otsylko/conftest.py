import pytest
import requests
from test_api_otsylko.endpoints.create_an_object import CreateObject
from test_api_otsylko.endpoints.delete_an_object import DeleteObject
from test_api_otsylko.endpoints.get_an_object import GetObject
from test_api_otsylko.endpoints.update_an_object import UpdateObject
from test_api_otsylko.endpoints.partly_update_an_object import PartlyUpdateObject

base_url = 'http://objapi.course.qa-practice.com/object'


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


@pytest.fixture()
def get_object_endpoint():
    return GetObject()


@pytest.fixture()
def create_object_endpoint():
    return CreateObject()


@pytest.fixture()
def update_object_endpoint():
    return UpdateObject()


@pytest.fixture()
def partial_update_endpoint():
    return PartlyUpdateObject()


@pytest.fixture()
def delete_endpoint():
    return DeleteObject()


@pytest.fixture()
def new_object_id(create_object_endpoint, delete_endpoint):
    body = {
        "name": "Test object 1",
        "data": {'color': 'blue', 'size': 'medium'}
    }
    create_object_endpoint.new_object_item(payload=body)
    object_id = create_object_endpoint.json['id']
    yield object_id
    print('deleting the object')
    delete_endpoint.delete_object(object_id)


@pytest.fixture()
def delete_after_test():
    created_ids = []
    yield created_ids
    for object_id in created_ids:
        requests.delete(f'{base_url}/{object_id}')
