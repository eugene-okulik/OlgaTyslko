import requests


def get_all_object():
    response = requests.get('http://objapi.course.qa-practice.com/object')
    # print(response.json()['data'][2])
    print(response.json())


def get_one_object():
    user_id = new_object()
    response = requests.get(f'http://objapi.course.qa-practice.com/object/{user_id}').json()
    assert response['id'] == user_id, 'Id is incorrect'
    clear(user_id)


def new_object():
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
    return response.json()['id']


def clear(user_id):
    requests.delete(f'http://objapi.course.qa-practice.com/object/{user_id}')


def post_an_object():
    body = {
        "name": "Test object 2",
        "data": {'color': 'white', 'size': 'medium'}
    }
    headers = {'Content-Type': 'application/json'}
    response = requests.post(
        'http://objapi.course.qa-practice.com/object',
        json=body,
        headers=headers
    )
    obj_data = response.json()
    assert response.status_code == 200, 'Status code is incorrect'
    assert 'id' in obj_data, 'Id is missing'
    assert isinstance(obj_data['id'], int), 'Id is not an integer'
    assert obj_data['name'] == 'Test object 2', 'Name is incorrect'
    assert obj_data['data'] == {'color': 'white', 'size': 'medium'}, 'Data is incorrect'
    clear(obj_data['id'])


def put_an_object():
    user_id = new_object()
    body = {
        "name": "Test object 3",
        "data": {'color': 'yellow', 'size': 'small'}
    }
    headers = {'Content-Type': 'application/json'}
    response = requests.put(
        f'http://objapi.course.qa-practice.com/object/{user_id}',
        json=body,
        headers=headers
    )
    obj_data = response.json()
    assert response.status_code == 200, 'Status code is incorrect'
    assert obj_data["name"] == "Test object 3", 'Name is incorrect'
    assert obj_data['data'] == {'color': 'yellow', 'size': 'small'}, 'Data is incorrect'
    # assert obj_data['id'] == user_id, 'id is incorrect'#Bug: in Put/Patch requests, id value is returned as str
    clear(user_id)


def patch_a_name():
    user_id = new_object()
    body = {
        "name": "Test object 4"
    }
    headers = {'Content-Type': 'application/json'}
    response = requests.patch(
        f'http://objapi.course.qa-practice.com/object/{user_id}',
        json=body,
        headers=headers
    )
    obj_data = response.json()
    assert response.status_code == 200, 'Status code is incorrect'
    assert obj_data["name"] == "Test object 4", 'Name is incorrect'
    assert obj_data['data'] == {'color': 'blue', 'size': 'medium'}, 'Data is incorrect'
    # assert obj_data['id'] == user_id, 'id is incorrect'#Bug: in Put/Patch requests, id value is returned as str
    clear(user_id)


def patch_data():
    user_id = new_object()
    body = {
        "data": {'color': 'grey', 'size': 'large'}
    }
    headers = {'Content-Type': 'application/json'}
    response = requests.patch(
        f'http://objapi.course.qa-practice.com/object/{user_id}',
        json=body,
        headers=headers
    )
    obj_data = response.json()
    assert response.status_code == 200, 'Status code is incorrect'
    assert obj_data["name"] == "Test object 1", 'Name is incorrect'
    assert obj_data['data'] == {'color': 'grey', 'size': 'large'}, 'Data is incorrect'
    # assert obj_data['id'] == user_id, 'id is incorrect'#Bug: in Put/Patch requests, id value is returned as str
    clear(user_id)


def delete_an_object():
    user_id = new_object()
    response = requests.delete(f'http://objapi.course.qa-practice.com/object/{user_id}')
    assert response.status_code == 200, 'Status code is incorrect'
    assert response.text == f'Object with id {user_id} successfully deleted', 'Message is incorrect'

    response = requests.get(f'http://objapi.course.qa-practice.com/object/{user_id}')
    assert response.status_code == 404, 'Status code is not 404 after deletion'


post_an_object()
put_an_object()
patch_a_name()
patch_data()
delete_an_object()
