from flask import jsonify, request
from app.my_project.service.user_service import UserService

user_service = UserService()

def get_all_users():
    users_dto_list = user_service.find_all_users()
    json_response = [user.to_dict() for user in users_dto_list]
    return jsonify(json_response), 200

def get_user_by_id(user_id):
    user_dto = user_service.find_user_by_id(user_id)
    if user_dto:
        return jsonify(user_dto.to_dict()), 200
    else:
        return jsonify({"error": "User not found"}), 404

def create_user():
    try:
        data = request.get_json()
        if not data or 'username' not in data or 'email' not in data:
            return jsonify({"error": "Missing 'username' or 'email'"}), 400
    except Exception:
        return jsonify({"error": "Invalid JSON"}), 400
        
    new_user_dto = user_service.create_user(data)
    
    if new_user_dto:
        return jsonify(new_user_dto.to_dict()), 201
    else:
        return jsonify({"error": "Failed to create user"}), 500

def update_user(user_id):
    try:
        data = request.get_json()
        if not data or 'username' not in data or 'email' not in data:
            return jsonify({"error": "Missing 'username' or 'email'"}), 400
    except Exception:
        return jsonify({"error": "Invalid JSON"}), 400
        
    updated_user_dto = user_service.update_user(user_id, data)
    
    if updated_user_dto:
        return jsonify(updated_user_dto.to_dict()), 200
    else:
        return jsonify({"error": "User not found or update failed"}), 404

def delete_user(user_id):
    success = user_service.delete_user(user_id)
    if success:
        return '', 204
    else:
        return jsonify({"error": "User not found"}), 404
    
def get_stats():
    try:
        stats = user_service.get_user_statistics()
        if stats:
            return jsonify(stats), 200
        else:
            return jsonify({"error": "Failed to get stats"}), 500
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    
def split_users():
    try:
        tables = user_service.create_random_user_tables()
        if tables:
            return jsonify({
                "message": "Users split successfully", 
                "created_tables": tables
            }), 201
        else:
            return jsonify({"error": "Failed to split users"}), 500
    except Exception as e:
        return jsonify({"error": str(e)}), 500 