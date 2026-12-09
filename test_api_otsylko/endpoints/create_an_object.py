import requests
import allure
from test_api_otsylko.endpoints.base_endpoint import BaseEndpoint


class CreateObject(BaseEndpoint):

    @allure.step('Create an object')
    def new_object_item(self, payload, headers=None):
        headers = headers if headers else self.headers
        self.response = requests.post(
            self.url,
            json=payload,
            headers=headers
        )
        try:
            self.json = self.response.json()
        except requests.exceptions.JSONDecodeError:
            self.json = None

        return self.response

    @allure.step('Check that object id is correct')
    def check_response_data_id_correct(self):
        assert 'id' in self.json, 'Id is missing'
        assert isinstance(self.json['id'], int), 'Id is not an integer'

    @allure.step('Check response status code is 400')
    def check_bad_request(self):
        assert self.response.status_code == 400, 'Bad request is incorrect'
