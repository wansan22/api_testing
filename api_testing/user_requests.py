from base_request import BaseRequest


class UserRequests(BaseRequest):
    def create_user(self, user_data):
        return self.post("user", user_data)

    def get_user(self, username, expected_error=False):
        return self.get("user", username, expected_error=expected_error)

    def update_user(self, username, user_data):
        return self.put("user", username, user_data)

    def delete_user(self, username, expected_error=False):
        return self.delete("user", username, expected_error=expected_error)                     