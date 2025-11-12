from utils.api_client import APIClient
from utils.helpers import load_json_schema
from jsonschema import validate

client = APIClient()

def test_get_all_products():
    res = client.get("/products")
    assert res.status_code == 200
    schema = load_json_schema("product_schema.json")
    for product in res.json():
        validate(instance=product, schema=schema)
