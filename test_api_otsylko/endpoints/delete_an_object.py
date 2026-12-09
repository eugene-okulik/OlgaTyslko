import allure
import requests

from test_api_otsylko.endpoints.base_endpoint import BaseEndpoint


class DeleteObject(BaseEndpoint):

    @allure.step('Delete an object')
    def delete_object(self, object_id, headers=None):
        headers = headers if headers else self.headers
        self.response = requests.delete(
            f'{self.url}/{object_id}',
            headers=headers
        )
        # self.json = self.response.json()

        return self.response

    @allure.step('Validate the message after deletion  an object')
    def check_message_after_deletion(self, object_id):
        assert self.response.text == f'Object with id {object_id} successfully deleted', 'Message is incorrect'

    @allure.step('Check that the object is deleted')
    def check_the_object_is_deleted(self, object_id):
        response = requests.get(f'{self.url}/{object_id}')
        assert response.status_code == 404, 'Status code is not 404 after deletion'
