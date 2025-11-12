from utils.api_client import APIClient
from utils.helpers import load_json_schema
from jsonschema import validate

client = APIClient()

def test_get_all_orders():
    res = client.get("/orders")
    assert res.status_code == 200
    schema = load_json_schema("order_schema.json")
    for order in res.json():
        validate(instance=order, schema=schema)
