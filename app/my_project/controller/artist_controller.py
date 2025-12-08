from flask import jsonify, request
from app.my_project.service.artist_service import ArtistService

artist_service = ArtistService()

def get_all_artists():
   
    artists_dto_list = artist_service.find_all_artists()
    json_response = [artist.to_dict() for artist in artists_dto_list]
    return jsonify(json_response), 200

def get_artist_by_id(artist_id):
  
    artist_dto = artist_service.find_artist_by_id(artist_id)
    if artist_dto:
        return jsonify(artist_dto.to_dict()), 200
    else:
        return jsonify({"error": "Artist not found"}), 404

def create_artist():
   
    try:
        data = request.get_json()
        if not data or 'name' not in data:
            return jsonify({"error": "Missing 'name' field"}), 400
    except Exception:
        return jsonify({"error": "Invalid JSON"}), 400
        
    new_artist_dto = artist_service.create_artist(data)
    
    if new_artist_dto:
        return jsonify(new_artist_dto.to_dict()), 201
    else:
        return jsonify({"error": "Failed to create artist"}), 500

def update_artist(artist_id):
    
    try:
        data = request.get_json()
        if not data or 'name' not in data:
            return jsonify({"error": "Missing 'name' field"}), 400
    except Exception:
        return jsonify({"error": "Invalid JSON"}), 400
        
    updated_artist_dto = artist_service.update_artist(artist_id, data)
    
    if updated_artist_dto:
        return jsonify(updated_artist_dto.to_dict()), 200
    else:
        return jsonify({"error": "Artist not found or update failed"}), 404

def delete_artist(artist_id):

    success = artist_service.delete_artist(artist_id)
    if success:
        return '', 204
    else:
        return jsonify({"error": "Artist not found"}), 404
    

def link_genre_to_artist():
    try:
        data = request.get_json()
        artist_name = data.get('artist_name')
        genre_name = data.get('genre_name')
        
        if not artist_name or not genre_name:
            return jsonify({"error": "artist_name and genre_name are required"}), 400
            
        success = artist_service.add_genre_to_artist_by_name(artist_name, genre_name)
        
        if success:
            return jsonify({"message": "Genre linked to Artist successfully"}), 201
        else:
            return jsonify({"error": "Failed to link (maybe names are wrong?)"}), 400
    except Exception as e:
        return jsonify({"error": str(e)}), 500