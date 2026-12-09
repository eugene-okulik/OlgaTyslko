import allure


class BaseEndpoint:
    url = 'http://objapi.course.qa-practice.com/object'
    response = None
    json = None
    headers = {'Content-Type': 'application/json'}

    @allure.step('Check the response body: name')
    def check_response_body_name(self, name):
        assert self.json['name'] == name, 'Name is incorrect'

    @allure.step('Check the response body: data')
    def check_response_body_data(self, data):
        assert self.json['data'] == data, 'Name is incorrect'

    @allure.step('Check the response status code is 200')
    def check_response_status_is_200(self):
        assert self.response.status_code == 200, 'Status code is incorrect'
