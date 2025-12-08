from flask import Blueprint, request
from app.my_project.controller import genre_controller

genre_bp = Blueprint('genre_bp', __name__, url_prefix='/genres')

@genre_bp.route('/', methods=['GET'])
def get_all_genres():
    return genre_controller.get_all_genres()

@genre_bp.route('/<int:genre_id>', methods=['GET'])
def get_genre(genre_id):
    return genre_controller.get_genre_by_id(genre_id)

@genre_bp.route('/', methods=['POST'])
def create_genre():
    return genre_controller.create_genre()

@genre_bp.route('/<int:genre_id>', methods=['PUT'])
def update_genre(genre_id):
    return genre_controller.update_genre(genre_id)

@genre_bp.route('/<int:genre_id>', methods=['DELETE'])
def delete_genre(genre_id):
    return genre_controller.delete_genre(genre_id)

@genre_bp.route('/procedure', methods=['POST'])
def create_via_proc():
    return genre_controller.create_genre_procedure()

@genre_bp.route('/batch_insert', methods=['POST'])
def batch_insert():
    return genre_controller.create_batch_genres()