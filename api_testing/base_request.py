import json
import allure
import requests


def _attach_response(response: requests.Response, request_type: str, data=None, attempt: int = 1) -> None:
    allure.attach(
        f"Attempt: {attempt}\nMethod: {request_type}\nURL: {response.url}\n"
        f"Status: {response.status_code} {response.reason}\n"
        f"Request body: {json.dumps(data, ensure_ascii=False, indent=2) if data is not None else '<none>'}",
        name=f"{request_type} request (attempt {attempt})",
        attachment_type=allure.attachment_type.TEXT,
    )
    try:
        body = json.dumps(response.json(), ensure_ascii=False, indent=2)
        kind = allure.attachment_type.JSON
    except ValueError:
        body = response.text
        kind = allure.attachment_type.TEXT
    allure.attach(body, name=f"{request_type} response", attachment_type=kind)


class BaseRequest:
    def __init__(self, base_url, debug_print: bool = False):
        self.base_url = base_url.rstrip("/")
        self.debug_print = debug_print
        self.headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

    @allure.step("HTTP {request_type} {url}")
    def _request(self, url, request_type, data=None, expected_error=False):
        stop_flag = False
        attempts = 0
        response = None

        while not stop_flag and attempts < 3:
            attempts += 1
            if request_type == "GET":
                response = requests.get(url, headers=self.headers, timeout=10)
            elif request_type == "POST":
                response = requests.post(url, headers=self.headers, json=data, timeout=10)
            elif request_type == "PUT":
                response = requests.put(url, headers=self.headers, json=data, timeout=10)
            else:
                response = requests.delete(url, headers=self.headers, timeout=10)

            _attach_response(response, request_type, data=data, attempt=attempts)

            if not expected_error and response.status_code == 200:
                stop_flag = True
            elif expected_error:
                stop_flag = True

        if self.debug_print and response is not None:
            import pprint

            pprint.pprint(f"{request_type} example")
            pprint.pprint(response.url)
            pprint.pprint(response.status_code)
            pprint.pprint(response.reason)
            pprint.pprint(response.text)
            try:
                pprint.pprint(response.json())
            except ValueError:
                pprint.pprint("<non-json response>")
            pprint.pprint("**********")

        return response

    def get(self, endpoint, endpoint_id="", expected_error=False):
        url = f"{self.base_url}/{endpoint}/{endpoint_id}".rstrip("/")
        return self._request(url, "GET", expected_error=expected_error)

    def post(self, endpoint, body, endpoint_id=None):
        url = f"{self.base_url}/{endpoint}" if endpoint_id is None else f"{self.base_url}/{endpoint}/{endpoint_id}"
        return self._request(url, "POST", data=body)

    def put(self, endpoint, endpoint_id, body):
        url = f"{self.base_url}/{endpoint}" if endpoint_id is None else f"{self.base_url}/{endpoint}/{endpoint_id}"
        return self._request(url, "PUT", data=body)

    def delete(self, endpoint, endpoint_id, expected_error=False):
        url = f"{self.base_url}/{endpoint}/{endpoint_id}"
        return self._request(url, "DELETE", expected_error=expected_error)