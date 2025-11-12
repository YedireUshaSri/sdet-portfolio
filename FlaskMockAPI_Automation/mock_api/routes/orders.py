from flask import Blueprint, jsonify, request
import json, os

orders_bp = Blueprint('orders', __name__)
DATA_PATH = os.path.join(os.path.dirname(__file__), '../data/orders.json')

def load_orders():
    with open(DATA_PATH, 'r') as f:
        return json.load(f)

@orders_bp.route('/orders', methods=['GET'])
def get_orders():
    return jsonify(load_orders())

@orders_bp.route('/orders', methods=['POST'])
def create_order():
    new_order = request.json
    orders = load_orders()
    new_order['id'] = max(o['id'] for o in orders) + 1
    orders.append(new_order)
    with open(DATA_PATH, 'w') as f:
        json.dump(orders, f, indent=2)
    return jsonify(new_order), 201
