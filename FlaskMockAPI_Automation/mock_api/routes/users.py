from flask import Blueprint, jsonify, request
import json, os

users_bp = Blueprint('users', __name__)
DATA_PATH = os.path.join(os.path.dirname(__file__), '../data/users.json')

def load_users():
    with open(DATA_PATH, 'r') as f:
        return json.load(f)

@users_bp.route('/users', methods=['GET'])
def get_users():
    return jsonify(load_users())

@users_bp.route('/users/<int:user_id>', methods=['GET'])
def get_user(user_id):
    users = load_users()
    user = next((u for u in users if u["id"] == user_id), None)
    if user:
        return jsonify(user)
    return jsonify({"error": "User not found"}), 404

@users_bp.route('/users', methods=['POST'])
def create_user():
    new_user = request.json
    users = load_users()
    new_user['id'] = max(u['id'] for u in users) + 1
    users.append(new_user)
    with open(DATA_PATH, 'w') as f:
        json.dump(users, f, indent=2)
    return jsonify(new_user), 201
