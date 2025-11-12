import requests
import yaml
import os

class APIClient:
    def __init__(self, env='dev'):
        with open(os.path.join("config", "config.yaml")) as f:
            config = yaml.safe_load(f)
        self.base_url = config['environments'][env]['base_url']

    def get(self, endpoint):
        return requests.get(f"{self.base_url}{endpoint}")

    def post(self, endpoint, data):
        return requests.post(f"{self.base_url}{endpoint}", json=data)
