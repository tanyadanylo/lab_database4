from app.utils.db_connector import get_db_connection
from app.my_project.domain.album import Album

class AlbumDAO:
    def find_by_artist_id(self, artist_id):

        conn = get_db_connection()
        if conn is None:
            return None
        
        cursor = conn.cursor(dictionary=True)
        query = "SELECT * FROM albums WHERE artist_id = %s"
        
        cursor.execute(query, (artist_id,))
        results = cursor.fetchall()
        
        albums = []
        for row in results:
            album = Album(
                id=row['id'],
                title=row['title'],
                artist_id=row['artist_id'],
                label_id=row.get('label_id'),
                release_year=row.get('release_year'),
                total_tracks=row.get('total_tracks')
            )
            albums.append(album)
            
        cursor.close()
        conn.close()
        return albums
    

    def find_all(self):
        """
        Отримує всі альбоми з бази даних.
        Повертає список [Album].
        """
        conn = get_db_connection()
        if conn is None:
            return None
        
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM albums")
        results = cursor.fetchall()
        
        albums = []
        for row in results:
            album = Album(
                id=row['id'],
                title=row['title'],
                artist_id=row['artist_id'],
                label_id=row.get('label_id'),
                release_year=row.get('release_year'),
                total_tracks=row.get('total_tracks')
            )
            albums.append(album)
            
        cursor.close()
        conn.close()
        return albums