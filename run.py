from flask import Flask, jsonify
from flask_cors import CORS

from app.utils.db_connector import get_db_connection

from app.my_project.route.genre_route import genre_bp
from app.my_project.route.artist_route import artist_bp
from app.my_project.route.album_route import album_bp
from app.my_project.route.user_route import user_bp
from app.my_project.route.concert_route import concert_bp 
app = Flask(__name__)
CORS(app)

app.register_blueprint(album_bp)
app.register_blueprint(artist_bp)
app.register_blueprint(user_bp)
app.register_blueprint(genre_bp)
app.register_blueprint(concert_bp)


@app.route('/')
def hello():
    """Тестовий ендпоінт, щоб перевірити, чи сервер працює."""
    return jsonify(message="Привіт! Мій Flask API працює!"), 200

@app.route('/db_test')
def test_db():
    """Тестовий ендпоінт для перевірки з'єднання з БД."""
    conn = get_db_connection()
    if conn:
        print("Підключення до MySQL успішне!")
        conn.close()
        return jsonify(message="Підключення до бази даних пройшло успішно!"), 200
    else:
        print("Не вдалося підключитися до бази даних.")
        return jsonify(error="Не вдалося підключитися до бази даних."), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)