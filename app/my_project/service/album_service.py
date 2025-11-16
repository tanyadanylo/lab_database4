from app.my_project.dao.album_dao import AlbumDAO
from app.my_project.dto.album_dto import AlbumDTO

from app.my_project.dao.artist_dao import ArtistDAO
from app.my_project.dto.artist_dto import ArtistDTO

class AlbumService:
    def __init__(self):
        self.album_dao = AlbumDAO()

    def _map_to_dto(self, album):
        return AlbumDTO(
            id=album.id,
            title=album.title,
            artist_id=album.artist_id,
            label_id=album.label_id,
            release_year=album.release_year,
            total_tracks=album.total_tracks
        )

    def find_albums_by_artist(self, artist_id):
        albums_domain = self.album_dao.find_by_artist_id(artist_id)
        if albums_domain:
            return [self._map_to_dto(album) for album in albums_domain]
        return [] 



class ArtistService:
    def __init__(self):
        self.artist_dao = ArtistDAO()
        self.album_dao = AlbumDAO() 

    def _map_artist_to_dto(self, artist, albums_dto_list):
        """
        Допоміжна функція для перетворення одного об'єкта Artist (Domain) в ArtistDTO.
        Тепер приймає список DTO альбомів.
        """
        return ArtistDTO(
            id=artist.id,
            name=artist.name,
            country=artist.country,
            debut_year=artist.debut_year,
            biography=artist.biography,
            albums_dto_list=albums_dto_list
        )
    
    def _map_album_to_dto(self, album):
        """
        Допоміжна функція для перетворення Album (Domain) в AlbumDTO.
        """
        return AlbumDTO(
            id=album.id,
            title=album.title,
            artist_id=album.artist_id,
            label_id=album.label_id,
            release_year=album.release_year,
            total_tracks=album.total_tracks
        )

    def find_all_artists(self):
        """
        Отримує всіх артистів, вкладає в них альбоми та повертає DTO.
        (Повністю переписаний метод)
        """
        all_artists_domain = self.artist_dao.find_all()
        if not all_artists_domain:
            return []

        all_albums_domain = self.album_dao.find_all()
        if not all_albums_domain:
            all_albums_domain = []

        albums_by_artist_id = {}
        for album in all_albums_domain:
            dto = self._map_album_to_dto(album)
            if album.artist_id not in albums_by_artist_id:
                albums_by_artist_id[album.artist_id] = []
            albums_by_artist_id[album.artist_id].append(dto)

        all_artists_dto = []
        for artist in all_artists_domain:
            artist_albums_dto = albums_by_artist_id.get(artist.id, [])
            
            artist_dto = self._map_artist_to_dto(artist, artist_albums_dto)
            all_artists_dto.append(artist_dto)
            
        return all_artists_dto

    def find_artist_by_id(self, artist_id):
        """
        Знаходить одного артиста за ID, вкладає його альбоми, та повертає DTO.
        """
        artist = self.artist_dao.find_by_id(artist_id)
        if not artist:
            return None
        
        albums_domain = self.album_dao.find_by_artist_id(artist_id)
        if not albums_domain:
            albums_domain = []

        albums_dto_list = [self._map_album_to_dto(album) for album in albums_domain]

        return self._map_artist_to_dto(artist, albums_dto_list)


    def create_artist(self, artist_data):
        """
        Створює нового артиста.
        """
        new_id = self.artist_dao.create(artist_data)
        
        if new_id:
            return self.find_artist_by_id(new_id)
        return None

    def update_artist(self, artist_id, artist_data):

        success = self.artist_dao.update(artist_id, artist_data)
        
        if success:
            return self.find_artist_by_id(artist_id)
        return None

    def delete_artist(self, artist_id):
        return self.artist_dao.delete(artist_id)