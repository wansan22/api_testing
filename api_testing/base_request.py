import requests
import pprint


class BaseRequest:
    def __init__(self, base_url):
        self.base_url = base_url.rstrip('/')
        self.headers = {
            'Accept': 'application/json',
            'Content-Type': 'application/json',
        }

    def _request(self, url, request_type, data=None, expected_error=False):
        stop_flag = False
        attempts = 0
        while not stop_flag and attempts < 3:
            attempts += 1
            if request_type == 'GET':
                response = requests.get(url, headers=self.headers, timeout=10)
            elif request_type == 'POST':
                response = requests.post(url, headers=self.headers, json=data, timeout=10)
            elif request_type == 'PUT':
                response = requests.put(url, headers=self.headers, json=data, timeout=10)
            else:
                response = requests.delete(url, headers=self.headers, timeout=10)

            if not expected_error and response.status_code == 200:
                stop_flag = True
            elif expected_error:
                stop_flag = True

        # log part
        pprint.pprint(f'{request_type} example')
        pprint.pprint(response.url)
        pprint.pprint(response.status_code)
        pprint.pprint(response.reason)
        pprint.pprint(response.text)
        try:
            pprint.pprint(response.json())
        except ValueError:
            pprint.pprint('<non-json response>')
        pprint.pprint('**********')
        return response

    def get(self, endpoint, endpoint_id='', expected_error=False):
        url = f'{self.base_url}/{endpoint}/{endpoint_id}'.rstrip('/')
        response = self._request(url, 'GET', expected_error=expected_error)
        return response

    def post(self, endpoint, body, endpoint_id=None):
        url = f'{self.base_url}/{endpoint}' if endpoint_id is None else f'{self.base_url}/{endpoint}/{endpoint_id}'
        response = self._request(url, 'POST', data=body)
        return response

    def put(self, endpoint, endpoint_id, body):
        url = f'{self.base_url}/{endpoint}' if endpoint_id is None else f'{self.base_url}/{endpoint}/{endpoint_id}'
        response = self._request(url, 'PUT', data=body)
        return response

    def delete(self, endpoint, endpoint_id, expected_error=False):
        url = f'{self.base_url}/{endpoint}/{endpoint_id}'
        response = self._request(url, 'DELETE', expected_error=expected_error)
        return response