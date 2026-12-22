import allure
import pytest
from models.store import OrderModel
from models.user import UserModel
from store_requests import StoreRequests
from user_requests import UserRequests
from utils.schema import validate_json_schema


class BaseApiTest:
    BASE_URL = "https://petstore.swagger.io/v2"

    @pytest.fixture(autouse=True)
    def setup_api(self):
        self.user_api = UserRequests(self.BASE_URL)
        self.store_api = StoreRequests(self.BASE_URL)


@allure.feature("Petstore API")
@allure.story("User CRUD")
class TestUserApi(BaseApiTest):
    @allure.title("Create, delete and verify 404 for user")
    def test_user_crud(self):
        user = UserModel()
        payload = user.model_dump(by_alias=True)

        created = False
        try:
            with allure.step(f"Create user {user.username}"):
                resp = self.user_api.create_user(payload)
                assert resp.status_code == 200
                created = True

            with allure.step(f"Delete user {user.username}"):
                resp = self.user_api.delete_user(user.username, expected_error=True)
                assert resp.status_code in (200, 404)
                created = False

            with allure.step(f"Verify user {user.username} is not found"):
                resp = self.user_api.get_user(user.username, expected_error=True)
                assert resp.status_code == 404
        finally:
            if created:
                with allure.step(f"Cleanup user {user.username}"):
                    resp = self.user_api.delete_user(user.username, expected_error=True)
                    assert resp.status_code in (200, 404)


@allure.feature("Petstore API")
@allure.story("Store CRUD")
class TestStoreApi(BaseApiTest):
    @allure.title("Inventory check and Order CRUD with Pydantic validation")
    def test_store_crud(self):
        with allure.step("Get store inventory"):
            resp = self.store_api.get_inventory()
            assert resp.status_code == 200
            assert isinstance(resp.json(), dict)

        order = OrderModel(pet_id=1, status="placed", complete=True)
        payload = order.model_dump(by_alias=True)

        try:
            with allure.step(f"Create order {order.id}"):
                resp = self.store_api.create_order(payload)
                assert resp.status_code == 200
                body = resp.json()
                validate_json_schema(body, OrderModel.model_json_schema(), "OrderModel")
                parsed_order = OrderModel.model_validate(body)
                assert parsed_order.id == order.id

            with allure.step(f"Get order {order.id}"):
                resp = self.store_api.get_order(order.id)
                assert resp.status_code == 200
                body = resp.json()
                validate_json_schema(body, OrderModel.model_json_schema(), "OrderModel")
                parsed_order = OrderModel.model_validate(body)
                assert parsed_order.status == "placed"
        finally:
            with allure.step(f"Cleanup order {order.id}"):
                resp = self.store_api.delete_order(order.id, expected_error=True)
                assert resp.status_code in (200, 404)