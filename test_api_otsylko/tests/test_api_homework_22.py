import pytest
import allure

TEST_DATA = [
    {
        "name": "Test object 5",
        "data": {'color': 'white', 'size': 'medium'}
    },
    {
        "name": "Test 10",
        "data": {'color': 'black', 'size': 'big'}
    },
    {
        "name": "new Test",
        "data": {'color': 'red', 'size': 'small'}
    }
]

NEGATIVE_DATA = [
    {
        "name": ["Test object 5"],
        "data": {'color': 'white', 'size': 'medium'}
    }
]


@allure.feature('Manipulation of Objects')
@allure.story('Post an object')
@allure.title('Создание объектов')
@pytest.mark.medium
@pytest.mark.parametrize('data', TEST_DATA)
def test_post_an_object(create_object_endpoint, data, delete_after_test):
    create_object_endpoint.new_object_item(payload=data)
    if 'id' in create_object_endpoint.json:
        delete_after_test.append(create_object_endpoint.json['id'])
    create_object_endpoint.check_response_status_is_200()
    create_object_endpoint.check_response_data_id_correct()
    create_object_endpoint.check_response_body_data(data['data'])
    create_object_endpoint.check_response_body_name(data['name'])


@allure.feature('Manipulation of Objects')
@allure.story('Post an object')
@allure.title('Создание объекта с невалидными данными')
@pytest.mark.parametrize('data', NEGATIVE_DATA)
def test_post_with_negative_data(create_object_endpoint, data):
    create_object_endpoint.new_object_item(payload=data)
    create_object_endpoint.check_bad_request()


@allure.feature('Objects')
@allure.story('Put an object')
@allure.title('Изменение объектов')
@pytest.mark.critical
def test_put_an_object(update_object_endpoint, new_object_id):
    payload = {
        "name": "Test object 3",
        "data": {'color': 'yellow', 'size': 'small'}
    }
    update_object_endpoint.makes_changes_in_object(new_object_id, payload)
    update_object_endpoint.check_response_status_is_200()
    update_object_endpoint.check_response_body_name(payload['name'])
    update_object_endpoint.check_response_body_data(payload['data'])


@allure.feature('Objects')
@allure.story('Patch object name')
@allure.title('Частичное изменение имени объекта')
def test_patch_an_object_name(partial_update_endpoint, new_object_id):
    payload = {
        "name": "Test object 4"
    }
    partial_update_endpoint.makes_some_changes_in_object(new_object_id, payload)
    partial_update_endpoint.check_response_status_is_200()
    partial_update_endpoint.check_response_body_name(payload['name'])


@allure.feature('Objects')
@allure.story('Patch object data')
@allure.title('Частичное изменение данных объекта')
def test_patch_an_object_data(partial_update_endpoint, new_object_id):
    payload = {
        "data": {'color': 'grey', 'size': 'large'}
    }
    partial_update_endpoint.makes_some_changes_in_object(new_object_id, payload)
    partial_update_endpoint.check_response_status_is_200()
    partial_update_endpoint.check_response_body_data(payload['data'])


@allure.feature('Objects')
@allure.story('Delete an object')
@allure.title('Удаление объектов')
@pytest.mark.critical
def test_delete_an_object(delete_endpoint, new_object_id):
    delete_endpoint.delete_object(new_object_id)
    delete_endpoint.check_response_status_is_200()
    delete_endpoint.check_message_after_deletion(new_object_id)
    delete_endpoint.check_the_object_is_deleted(new_object_id)


@allure.feature('Objects')
@allure.story('Get an object')
@allure.title('Получение объекта')
@pytest.mark.medium
def test_get_an_object(get_object_endpoint, new_object_id):
    get_object_endpoint.get_object(new_object_id)
    get_object_endpoint.check_response_id_is_correct(new_object_id)
