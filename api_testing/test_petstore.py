import time
import pytest
from store_requests import StoreRequests
from user_requests import UserRequests


class BaseApiTest:
    BASE_URL = "https://petstore.swagger.io/v2"

    @pytest.fixture(autouse=True)
    def setup_api(self):
        self.user_api = UserRequests(self.BASE_URL)
        self.store_api = StoreRequests(self.BASE_URL)


class TestUserApi(BaseApiTest):
    def test_user_crud(self):
        suffix = int(time.time())
        username = f"qa_user_{suffix}"
        payload = {
            "id": suffix % 1_000_000,
            "username": username,
            "firstName": "Kirill",
            "lastName": "Test",
            "email": "qa@example.com",
            "password": "secret",
            "phone": "1234567890",
            "userStatus": 1,
        }

        created = False
        try:
            resp = self.user_api.create_user(payload)
            assert resp.status_code == 200
            created = True

            resp = self.user_api.delete_user(username, expected_error=True)
            assert resp.status_code in (200, 404)
            created = False

            resp = self.user_api.get_user(username, expected_error=True)
            assert resp.status_code == 404
        finally:
            if created:
                resp = self.user_api.delete_user(username, expected_error=True)
                assert resp.status_code in (200, 404)


class TestStoreApi(BaseApiTest):
    def test_store_crud(self):
        resp = self.store_api.get_inventory()
        assert resp.status_code == 200
        assert isinstance(resp.json(), dict)

        order_id = (int(time.time()) % 100_000) + 10_000
        payload = {
            "id": order_id,
            "petId": 1,
            "quantity": 1,
            "shipDate": "2026-12-21T11:48:00.000Z",
            "status": "placed",
            "complete": True,
        }

        try:
            resp = self.store_api.create_order(payload)
            assert resp.status_code == 200
            assert resp.json()["id"] == order_id

            resp = self.store_api.get_order(order_id)
            assert resp.status_code == 200
            assert resp.json()["status"] == "placed"
        finally:
            resp = self.store_api.delete_order(order_id, expected_error=True)
            assert resp.status_code in (200, 404)