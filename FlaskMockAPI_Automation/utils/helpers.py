import json
import os

def load_json_schema(filename):
    path = os.path.join("schemas", filename)
    with open(path, 'r') as f:
        return json.load(f)
