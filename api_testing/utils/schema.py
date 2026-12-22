import allure
from jsonschema import validate


@allure.step("Validate JSON schema: {title}")
def validate_json_schema(payload: dict, schema: dict, title: str = "model") -> None:
    validate(instance=payload, schema=schema)