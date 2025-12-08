from flask import Blueprint
from app.my_project.controller import user_controller

user_bp = Blueprint('user_bp', __name__, url_prefix='/users')

@user_bp.route('/', methods=['GET'])
def get_all_users():
    return user_controller.get_all_users()

@user_bp.route('/<int:user_id>', methods=['GET'])
def get_user(user_id):
    return user_controller.get_user_by_id(user_id)

@user_bp.route('/', methods=['POST'])
def create_user():
    return user_controller.create_user()

@user_bp.route('/<int:user_id>', methods=['PUT'])
def update_user(user_id):
    return user_controller.update_user(user_id)

@user_bp.route('/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    return user_controller.delete_user(user_id)

@user_bp.route('/stats', methods=['GET'])
def get_stats():
    return user_controller.get_stats()

@user_bp.route('/split_cursor', methods=['POST'])
def split_users():
    return user_controller.split_users()