from flask import jsonify
from app.my_project.service.album_service import AlbumService

album_service = AlbumService()

def get_albums_by_artist(artist_id):

    albums_dto_list = album_service.find_albums_by_artist(artist_id)
    
    json_response = [album.to_dict() for album in albums_dto_list]
    
    return jsonify(json_response), 200