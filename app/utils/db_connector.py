import yaml
import mysql.connector

try:
    with open('app/config/app.yml', 'r') as file:
        config = yaml.safe_load(file)
        db_config = config['mysql']
        print("Конфігурацію бази даних завантажено успішно (з db_connector).")
except Exception as e:
    print(f"Помилка завантаження app.yml: {e}")
    db_config = None

def get_db_connection():
    if db_config is None:
        print("Помилка: конфігурація БД не завантажена.")
        return None

    try:
        conn = mysql.connector.connect(**db_config)
        return conn
    except mysql.connector.Error as err:
        print(f"Помилка підключення до БД: {err}")
        return None