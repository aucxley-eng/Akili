from flask import Blueprint, request, jsonify
from app.services.user_services import create_new_user, authenticate_user

user_bp = Blueprint('user_routes', __name__)

# FIX: Changed 'method' to 'methods' (plural)
@user_bp.route('/signup', methods=['POST'])
def signup():
    data = request.get_json()
    result, status_code = create_new_user(data)
    return jsonify(result), status_code

# FIX: Changed 'method' to 'methods' (plural)
@user_bp.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    result, status_code = authenticate_user(data)
    return jsonify(result), status_code