import requests
import allure
from test_api_otsylko.endpoints.base_endpoint import BaseEndpoint


class GetObject(BaseEndpoint):

    @allure.step('Get an object')
    def get_object(self, object_id, headers=None):
        headers = headers if headers else self.headers
        self.response = requests.get(
            f'{self.url}/{object_id}',
            headers=headers
        )
        self.json = self.response.json()

        return self.response

    @allure.step('Validation that response id is correct')
    def check_response_id_is_correct(self, object_id):
        assert self.json['id'] == object_id
