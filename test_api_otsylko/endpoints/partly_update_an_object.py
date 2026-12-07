import allure
import requests

from test_api_otsylko.endpoints.base_endpoint import BaseEndpoint


class PartlyUpdateObject(BaseEndpoint):

    @allure.step('Partly update an object')
    def makes_some_changes_in_object(self, object_id, payload, headers=None):
        headers = headers if headers else self.headers
        self.response = requests.patch(
            f'{self.url}/{object_id}',
            json=payload,
            headers=headers
        )
        self.json = self.response.json()

        return self.response
