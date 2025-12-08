from app.utils.db_connector import get_db_connection
from app.my_project.domain.artist import Artist 

class ArtistDAO:
    def find_all(self):

        conn = get_db_connection()
        if conn is None:
            return None
        
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM artists") 
        results = cursor.fetchall()
        
        artists = []
        for row in results:
            artist = Artist(
                id=row['id'], 
                name=row['name'], 
                country=row.get('country'),
                debut_year=row.get('debut_year'),
                biography=row.get('biography')
            )
            artists.append(artist)
            
        cursor.close()
        conn.close()
        return artists
    
    def find_by_id(self, artist_id):
        conn = get_db_connection()
        if conn is None:
            return None
        
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM artists WHERE id = %s", (artist_id,)) 
        row = cursor.fetchone()
        
        cursor.close()
        conn.close()
        
        if row:
            return Artist(
                id=row['id'], 
                name=row['name'], 
                country=row.get('country'),
                debut_year=row.get('debut_year'),
                biography=row.get('biography')
            )
        return None

    def create(self, artist_data):
        conn = get_db_connection()
        if conn is None:
            return None
        
        cursor = conn.cursor()
        query = "INSERT INTO artists (name, country, debut_year, biography) VALUES (%s, %s, %s, %s)"
        values = (
            artist_data['name'], 
            artist_data.get('country'),
            artist_data.get('debut_year'),
            artist_data.get('biography')
        )
        
        cursor.execute(query, values)
        conn.commit()
        
        new_id = cursor.lastrowid
        
        cursor.close()
        conn.close()
        return new_id

    def update(self, artist_id, artist_data):
        conn = get_db_connection()
        if conn is None:
            return False
        
        cursor = conn.cursor()
        query = "UPDATE artists SET name = %s, country = %s, debut_year = %s, biography = %s WHERE id = %s"
        values = (
            artist_data.get('name'), 
            artist_data.get('country'),
            artist_data.get('debut_year'),
            artist_data.get('biography'),
            artist_id
        )
        
        cursor.execute(query, values)
        conn.commit()
        
        rows_affected = cursor.rowcount
        
        cursor.close()
        conn.close()
        return rows_affected > 0

    def delete(self, artist_id):
        conn = get_db_connection()
        if conn is None:
            return False
        
        cursor = conn.cursor()
        query = "DELETE FROM artists WHERE id = %s"
        
        cursor.execute(query, (artist_id,))
        conn.commit()
        
        rows_affected = cursor.rowcount
        
        cursor.close()
        conn.close()
        return rows_affected > 0
    
    def link_genre_by_name(self, artist_name, genre_name):
        """
        Викликає процедуру для зв'язування артиста і жанру за їхніми назвами.
        """
        conn = get_db_connection()
        cursor = conn.cursor()
        
        try:
            cursor.callproc('link_artist_genre_by_name', [artist_name, genre_name])
            conn.commit()
            cursor.close()
            conn.close()
            return True
        except Exception as e:
            print(f"Error calling procedure: {e}")
            cursor.close()
            conn.close()
            return False