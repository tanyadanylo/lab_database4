from flask import jsonify, request
from app.my_project.service.genre_service import GenreService

genre_service = GenreService()

def get_all_genres():

    genres_dto_list = genre_service.find_all_genres()

    json_response = [genre.to_dict() for genre in genres_dto_list]

    return jsonify(json_response), 200 

def get_genre_by_id(genre_id):

    genre_dto = genre_service.find_genre_by_id(genre_id)

    if genre_dto:
        return jsonify(genre_dto.to_dict()), 200
    else:
        return jsonify({"error": "Genre not found"}), 404 

def create_genre():

    try:
        data = request.get_json()
        if not data or 'name' not in data:
            return jsonify({"error": "Missing 'name' field"}), 400 
    except Exception:
        return jsonify({"error": "Invalid JSON"}), 400 

    new_genre_dto = genre_service.create_genre(data)

    if new_genre_dto:
        return jsonify(new_genre_dto.to_dict()), 201 
    else:
        return jsonify({"error": "Failed to create genre"}), 500 

def update_genre(genre_id):

    try:
        data = request.get_json()
        if not data or 'name' not in data:
            return jsonify({"error": "Missing 'name' field"}), 400 
    except Exception:
        return jsonify({"error": "Invalid JSON"}), 400

    updated_genre_dto = genre_service.update_genre(genre_id, data)

    if updated_genre_dto:
        return jsonify(updated_genre_dto.to_dict()), 200 
    else:
        return jsonify({"error": "Genre not found or update failed"}), 404 

def delete_genre(genre_id):

    success = genre_service.delete_genre(genre_id)

    if success:
        return '', 204
    else:
        return jsonify({"error": "Genre not found"}), 404 
    



def get_genres_by_artist(artist_id):

    genres_dto_list = genre_service.find_genres_by_artist(artist_id)

    json_response = [genre.to_dict() for genre in genres_dto_list]

    return jsonify(json_response), 200