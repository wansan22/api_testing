from base_request import BaseRequest


class StoreRequests(BaseRequest):
    def get_inventory(self):
        return self.get("store", "inventory")

    def create_order(self, order_data):
        return self.post("store/order", order_data)

    def get_order(self, order_id, expected_error=False):
        return self.get("store/order", order_id, expected_error=expected_error)

    def delete_order(self, order_id, expected_error=False):
        return self.delete("store/order", order_id, expected_error=expected_error)