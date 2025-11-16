from app.utils.db_connector import get_db_connection
from app.my_project.domain.user import User

class UserDAO:
    """
    DAO для таблиці 'users'.
    """
    def find_all(self):
        conn = get_db_connection()
        if conn is None:
            return None
        
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM users")
        results = cursor.fetchall()
        
        users = []
        for row in results:
            user = User(
                id=row['id'], 
                username=row['username'], 
                full_name=row.get('full_name'),
                email=row.get('email'),
                country=row.get('country'),
                age=row.get('age'),
                created_at=row.get('created_at')
            )
            users.append(user)
            
        cursor.close()
        conn.close()
        return users

    def find_by_id(self, user_id):
        conn = get_db_connection()
        if conn is None:
            return None
        
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM users WHERE id = %s", (user_id,))
        row = cursor.fetchone()
        
        cursor.close()
        conn.close()
        
        if row:
            return User(
                id=row['id'], 
                username=row['username'], 
                full_name=row.get('full_name'),
                email=row.get('email'),
                country=row.get('country'),
                age=row.get('age'),
                created_at=row.get('created_at')
            )
        return None

    def create(self, user_data):
        conn = get_db_connection()
        if conn is None:
            return None
        
        cursor = conn.cursor()
        query = """
            INSERT INTO users (username, full_name, email, country, age, created_at) 
            VALUES (%s, %s, %s, %s, %s, %s)
        """
        values = (
            user_data['username'], 
            user_data.get('full_name'),
            user_data['email'],
            user_data.get('country'),
            user_data.get('age'),
            user_data.get('created_at') 
        )
        
        cursor.execute(query, values)
        conn.commit()
        
        new_id = cursor.lastrowid
        
        cursor.close()
        conn.close()
        return new_id

    def update(self, user_id, user_data):
        conn = get_db_connection()
        if conn is None:
            return False
        
        cursor = conn.cursor()
        query = """
            UPDATE users SET 
            username = %s, full_name = %s, email = %s, country = %s, age = %s, created_at = %s 
            WHERE id = %s
        """
        values = (
            user_data['username'], 
            user_data.get('full_name'),
            user_data['email'],
            user_data.get('country'),
            user_data.get('age'),
            user_data.get('created_at'),
            user_id
        )
        
        cursor.execute(query, values)
        conn.commit()
        rows_affected = cursor.rowcount
        cursor.close()
        conn.close()
        return rows_affected > 0

    def delete(self, user_id):
        conn = get_db_connection()
        if conn is None:
            return False
        
        cursor = conn.cursor()
        query = "DELETE FROM users WHERE id = %s"
        
        cursor.execute(query, (user_id,))
        conn.commit()
        rows_affected = cursor.rowcount
        cursor.close()
        conn.close()
        return rows_affected > 0