from app.my_project.dao.genre_dao import GenreDAO
from app.my_project.dto.genre_dto import GenreDTO

class GenreService:
    def __init__(self):
        self.genre_dao = GenreDAO()

    def _map_to_dto(self, genre):
        return GenreDTO(
            id=genre.id,
            name=genre.name,
            description=genre.description
        )

    def find_all_genres(self):

        all_genres_domain = self.genre_dao.find_all()

        if all_genres_domain is None:
            return None 
        all_genres_dto = []
        for genre in all_genres_domain:
            all_genres_dto.append(self._map_to_dto(genre))

        return all_genres_dto

    def find_genre_by_id(self, genre_id):
        genre = self.genre_dao.find_by_id(genre_id)

        if genre:
            return self._map_to_dto(genre)

        return None

    def create_genre(self, genre_data):

        new_id = self.genre_dao.create(genre_data)

        if new_id:
            new_genre = self.genre_dao.find_by_id(new_id)
            return self._map_to_dto(new_genre)

        return None

    def update_genre(self, genre_id, genre_data):
        success = self.genre_dao.update(genre_id, genre_data)

        if success:
            updated_genre = self.genre_dao.find_by_id(genre_id)
            return self._map_to_dto(updated_genre)

        return None

    def delete_genre(self, genre_id):

        return self.genre_dao.delete(genre_id) 
    

    def find_genres_by_artist(self, artist_id):
        genres_domain = self.genre_dao.find_by_artist_id(artist_id)
        if genres_domain:
            return [self._map_to_dto(genre) for genre in genres_domain]
        return [] 
   
    def create_genre_proc(self, name, description):
        return self.genre_dao.create_via_procedure(name, description)
    
    def create_noname_genres(self):
        return self.genre_dao.create_batch_nonames()