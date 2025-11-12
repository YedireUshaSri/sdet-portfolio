from utils.api_client import APIClient
from utils.helpers import load_json_schema
from jsonschema import validate
import pytest

client = APIClient()

def test_get_all_users():
    res = client.get("/users")
    assert res.status_code == 200
    schema = load_json_schema("user_schema.json")
    for user in res.json():
        validate(instance=user, schema=schema)

@pytest.mark.parametrize("user_id, expected_code", [(1, 200), (999, 404)])
def test_get_user_by_id(user_id, expected_code):
    res = client.get(f"/users/{user_id}")
    assert res.status_code == expected_code
