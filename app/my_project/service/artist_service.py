from app.my_project.dao.artist_dao import ArtistDAO
from app.my_project.dto.artist_dto import ArtistDTO
# --- НОВІ ІМПОРТИ ---
from app.my_project.dao.genre_dao import GenreDAO
from app.my_project.dto.genre_dto import GenreDTO
from app.my_project.domain.genre import Genre 

class ArtistService:
    def __init__(self):
        self.artist_dao = ArtistDAO()
        self.genre_dao = GenreDAO() 

    def _map_artist_to_dto(self, artist, genres_dto_list):
        """
        Допоміжна функція: мапить Artist (Domain) в ArtistDTO.
        """
        return ArtistDTO(
            id=artist.id,
            name=artist.name,
            country=artist.country,
            debut_year=artist.debut_year,
            biography=artist.biography,
            genres_dto_list=genres_dto_list 
        )

    def _map_genre_to_dto(self, genre):
        """
        Допоміжна функція: мапить Genre (Domain або dict) в GenreDTO.
        """
        if isinstance(genre, dict):
            
            return GenreDTO(
                id=genre['id'],
                name=genre['name'],
                description=genre.get('description')
            )
        else:
            return GenreDTO(
                id=genre.id,
                name=genre.name,
                description=genre.description
            )

    def find_all_artists(self):
        """
        Отримує ВСІХ артистів, вкладає в них їхні жанри.
        """
        all_artists_domain = self.artist_dao.find_all()
        if not all_artists_domain:
            return []

        all_genre_relations = self.genre_dao.find_all_artist_genre_relations()

        genres_by_artist_id = {}
        for relation in all_genre_relations:
            artist_id = relation['artist_id']
            genre_dto = self._map_genre_to_dto(relation)

            if artist_id not in genres_by_artist_id:
                genres_by_artist_id[artist_id] = []
            genres_by_artist_id[artist_id].append(genre_dto)

        all_artists_dto = []
        for artist in all_artists_domain:
            artist_genres_dto = genres_by_artist_id.get(artist.id, [])

            artist_dto = self._map_artist_to_dto(artist, artist_genres_dto)
            all_artists_dto.append(artist_dto)

        return all_artists_dto

    def find_artist_by_id(self, artist_id):
        """
        Знаходить ОДНОГО артиста за ID, вкладає його жанри.
        """
        artist = self.artist_dao.find_by_id(artist_id)
        if not artist:
            return None

        genres_domain = self.genre_dao.find_by_artist_id(artist_id)
        if not genres_domain:
            genres_domain = []

        genres_dto_list = [self._map_genre_to_dto(genre) for genre in genres_domain]

        return self._map_artist_to_dto(artist, genres_dto_list)


    def create_artist(self, artist_data):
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
    
    def add_genre_to_artist_by_name(self, artist_name, genre_name):
        return self.artist_dao.link_genre_by_name(artist_name, genre_name)