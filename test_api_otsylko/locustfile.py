from locust import HttpUser, task, between
import random
import logging


class ObjectUser(HttpUser):
    host = 'http://objapi.course.qa-practice.com'
    headers = {'Content-Type': 'application/json'}
    wait_time = between(1, 3)
    created_ids = None

    def on_start(self):
        self.created_ids = []

    def _log_if_404(self, response, method_name, object_id):
        if response.status_code == 404:
            logging.warning(f"DEBUG 404 [{method_name}]: object_id={object_id}, exist_objects_ids={self.created_ids}")

    @task(5)
    def get_all_objects(self):
        self.client.get(
            '/object',
            headers=self.headers
        )

    @task(4)
    def get_one_object(self):
        object_id = random.choice(self.created_ids) if self.created_ids else random.choice([1, 5, 10, 15, 20])
        response = self.client.get(
            f'/object/{object_id}',
            headers=self.headers,
            name='/object/[id]'
        )
        self._log_if_404(response, 'GET', object_id)

    @task(3)
    def create_object(self):
        payload = {
            "name": f"Load test object {random.randint(1, 1000)}",
            "data": {"color": "red", "size": "large"}
        }
        response = self.client.post(
            '/object',
            json=payload,
            headers=self.headers
        )
        if response.status_code == 200:
            try:
                object_id = response.json().get('id')
                if object_id:
                    self.created_ids.append(object_id)
            except ValueError:
                pass

    @task(2)
    def put_object(self):
        if not self.created_ids:
            return

        object_id = random.choice(self.created_ids)
        payload = {
            "name": "Updated using PUT",
            "data": {"color": "green", "size": "medium"}
        }
        response = self.client.put(
            f'/object/{object_id}',
            json=payload,
            headers=self.headers,
            name='/object/[id]'
        )
        self._log_if_404(response, 'PUT', object_id)

    @task(2)
    def patch_object(self):
        if not self.created_ids:
            return
        object_id = random.choice(self.created_ids)
        payload = {
            "data": {'color': 'grey', 'size': 'large'}
        }
        response = self.client.patch(
            f'/object/{object_id}',
            json=payload,
            headers=self.headers,
            name='/object/[id]'
        )
        self._log_if_404(response, 'PATCH', object_id)

    @task(1)
    def delete_object(self):
        if not self.created_ids:
            return
        object_id = self.created_ids.pop()
        response = self.client.delete(
            f'/object/{object_id}',
            headers=self.headers,
            name='/object/[id]'
        )
        self._log_if_404(response, 'DELETE', object_id)

    def on_stop(self):
        while self.created_ids:
            object_id = self.created_ids.pop()
            self.client.delete(f'/object/{object_id}', headers=self.headers, name='/object/[id]')
