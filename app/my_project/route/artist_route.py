from flask import Blueprint
from app.my_project.controller import artist_controller
from app.my_project.controller import genre_controller

artist_bp = Blueprint('artist_bp', __name__, url_prefix='/artists')

@artist_bp.route('/', methods=['GET'])
def get_all_artists():
    return artist_controller.get_all_artists()

@artist_bp.route('/<int:artist_id>', methods=['GET'])
def get_artist(artist_id):
    return artist_controller.get_artist_by_id(artist_id)

@artist_bp.route('/', methods=['POST'])
def create_artist():
    return artist_controller.create_artist()

@artist_bp.route('/<int:artist_id>', methods=['PUT'])
def update_artist(artist_id):
    return artist_controller.update_artist(artist_id)

@artist_bp.route('/<int:artist_id>', methods=['DELETE'])
def delete_artist(artist_id):
    return artist_controller.delete_artist(artist_id)

@artist_bp.route('/<int:artist_id>/genres', methods=['GET'])
def get_artist_genres(artist_id):
    return genre_controller.get_genres_by_artist(artist_id)

@artist_bp.route('/link_genre', methods=['POST'])
def link_genre():
    return artist_controller.link_genre_to_artist()