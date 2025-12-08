from flask import jsonify, request
from app.my_project.service.concert_service import ConcertService

concert_service = ConcertService()

def get_all_concerts():
    return jsonify([c.to_dict() for c in concert_service.find_all_concerts()]), 200

def create_concert():
    try:
        data = request.get_json()
        new_id = concert_service.create_concert(data)
        return jsonify({"message": "Concert created", "id": new_id}), 201
    except Exception as e:
        # ОСЬ ТУТ ми ловимо помилку від ТРИГЕРА
        return jsonify({"error": str(e)}), 500