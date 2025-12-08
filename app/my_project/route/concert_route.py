from flask import Blueprint
from app.my_project.controller import concert_controller

concert_bp = Blueprint('concert_bp', __name__, url_prefix='/concerts')

@concert_bp.route('/', methods=['GET'])
def get_all():
    return concert_controller.get_all_concerts()

@concert_bp.route('/', methods=['POST'])
def create():
    return concert_controller.create_concert()