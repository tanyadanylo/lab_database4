from app.utils.db_connector import get_db_connection
from app.my_project.domain.genre import Genre
class GenreDAO:

    def find_all(self):
        conn = get_db_connection()
        if conn is None:
            return None

        cursor = conn.cursor(dictionary=True) 
        cursor.execute("SELECT * FROM genres")
        results = cursor.fetchall()

        genres = []
        for row in results:
            genre = Genre(
                id=row['id'], 
                name=row['name'], 
                description=row['description']
            )
            genres.append(genre)

        cursor.close()
        conn.close()
        return genres

    def find_by_id(self, genre_id):
        conn = get_db_connection()
        if conn is None:
            return None

        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM genres WHERE id = %s", (genre_id,))
        row = cursor.fetchone() 

        cursor.close()
        conn.close()

        if row:
            return Genre(
                id=row['id'], 
                name=row['name'], 
                description=row['description']
            )
        return None

    def create(self, genre_data):
        conn = get_db_connection()
        if conn is None:
            return None

        cursor = conn.cursor()
        query = "INSERT INTO genres (name, description) VALUES (%s, %s)"
        values = (genre_data['name'], genre_data.get('description'))

        cursor.execute(query, values)
        conn.commit() 

        new_id = cursor.lastrowid 
        cursor.close()
        conn.close()
        return new_id

    def update(self, genre_id, genre_data):
        conn = get_db_connection()
        if conn is None:
            return False

        cursor = conn.cursor()
        query = "UPDATE genres SET name = %s, description = %s WHERE id = %s"
        values = (genre_data['name'], genre_data.get('description'), genre_id)

        cursor.execute(query, values)
        conn.commit()

        rows_affected = cursor.rowcount 

        cursor.close()
        conn.close()
        return rows_affected > 0 

    def delete(self, genre_id):
        conn = get_db_connection()
        if conn is None:
            return False

        cursor = conn.cursor()
        query = "DELETE FROM genres WHERE id = %s"

        cursor.execute(query, (genre_id,))
        conn.commit()

        rows_affected = cursor.rowcount

        cursor.close()
        conn.close()
        return rows_affected > 0 
    

    def find_by_artist_id(self, artist_id):
        conn = get_db_connection()
        if conn is None:
            return None

        cursor = conn.cursor(dictionary=True)

        query = """
            SELECT g.id, g.name, g.description
            FROM genres g
            JOIN artist_genres ag ON g.id = ag.genre_id
            WHERE ag.artist_id = %s
        """

        cursor.execute(query, (artist_id,))
        results = cursor.fetchall()

        genres = []
        for row in results:
            genre = Genre(
                id=row['id'],
                name=row['name'],
                description=row.get('description')
            )
            genres.append(genre)

        cursor.close()
        conn.close()
        return genres
    


    def find_all_artist_genre_relations(self):
        """
        Ефективно дістає всі жанри для всіх артистів одним JOIN.
        Повертає список словників: [{'artist_id': 1, 'id': 1, 'name': 'Pop', ...}, ...]
        """
        conn = get_db_connection()
        if conn is None:
            return []

        cursor = conn.cursor(dictionary=True)

        query = """
            SELECT 
                ag.artist_id, 
                g.id, 
                g.name, 
                g.description
            FROM artist_genres ag
            JOIN genres g ON ag.genre_id = g.id
            ORDER BY ag.artist_id;
        """

        cursor.execute(query)
        results = cursor.fetchall()

        cursor.close()
        conn.close()
        return results
    def create_via_procedure(self, name, description):
        """
        Викликає збережену процедуру 'create_genre_proc'.
        """
        conn = get_db_connection()
        cursor = conn.cursor()
        
        try:
            # Виклик процедури
            cursor.callproc('create_genre_proc', [name, description])
            conn.commit()
            cursor.close()
            conn.close()
            return True
        except Exception as e:
            print(f"Error calling procedure: {e}")
            cursor.close()
            conn.close()
            return False
    
    def create_batch_nonames(self):
        """
        Викликає процедуру для вставки 10 'Noname' жанрів.
        """
        conn = get_db_connection()
        cursor = conn.cursor()
        
        try:
            cursor.callproc('insert_noname_genres')
            conn.commit()
            cursor.close()
            conn.close()
            return True
        except Exception as e:
            print(f"Error calling procedure: {e}")
            cursor.close()
            conn.close()
            return False