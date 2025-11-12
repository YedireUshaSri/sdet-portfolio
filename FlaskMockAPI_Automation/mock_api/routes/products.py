from flask import Blueprint, jsonify, request
import json, os

products_bp = Blueprint('products', __name__)
DATA_PATH = os.path.join(os.path.dirname(__file__), '../data/products.json')

def load_products():
    with open(DATA_PATH, 'r') as f:
        return json.load(f)

@products_bp.route('/products', methods=['GET'])
def get_products():
    return jsonify(load_products())

@products_bp.route('/products/<int:pid>', methods=['GET'])
def get_product(pid):
    products = load_products()
    product = next((p for p in products if p["id"] == pid), None)
    if product:
        return jsonify(product)
    return jsonify({"error": "Product not found"}), 404
