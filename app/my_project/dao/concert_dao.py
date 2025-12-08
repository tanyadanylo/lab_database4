from app.utils.db_connector import get_db_connection
from app.my_project.domain.concert import Concert

class ConcertDAO:
    def find_all(self):
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM concerts")
        results = cursor.fetchall()
        concerts = [Concert(**row) for row in results]
        cursor.close()
        conn.close()
        return concerts

    def create(self, data):
        conn = get_db_connection()
        cursor = conn.cursor()
        
        # Тут ми намагаємось вставити дані. 
        # Якщо Artist ID неправильний, ТРИГЕР викине помилку,
        # і Python зупиниться тут з винятком (Exception).
        query = """
            INSERT INTO concerts (artist_id, location, concert_date, ticket_price)
            VALUES (%s, %s, %s, %s)
        """
        values = (data['artist_id'], data['location'], data['concert_date'], data['ticket_price'])
        
        try:
            cursor.execute(query, values)
            conn.commit()
            new_id = cursor.lastrowid
            cursor.close()
            conn.close()
            return new_id
        except Exception as e:
            # Ми ловимо помилку від тригера і друкуємо її
            print(f"SQL Error: {e}")
            cursor.close()
            conn.close()
            # "Прокидаємо" помилку далі, щоб контролер її побачив
            raise e