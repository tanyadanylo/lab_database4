from flask import Blueprint
from app.my_project.controller import album_controller

album_bp = Blueprint('album_bp', __name__, url_prefix='/artists')

@album_bp.route('/<int:artist_id>/albums', methods=['GET'])
def get_albums(artist_id):
    return album_controller.get_albums_by_artist(artist_id)