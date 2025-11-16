class ArtistDTO:
    """
    Data Transfer Object (DTO) для Артиста.
    Тепер включає список жанрів.
    """
    def __init__(self, id, name, country, debut_year, biography, genres_dto_list):
        self.id = id
        self.name = name
        self.country = country
        self.debut_year = debut_year
        self.biography = biography
        self.genres = genres_dto_list 

    def to_dict(self):
        """
        Перетворює об'єкт ArtistDTO на словник (для JSON-серіалізації).
        Також перетворює вкладені жанри.
        """
        return {
            "id": self.id,
            "name": self.name,
            "country": self.country,
            "debut_year": self.debut_year,
            "biography": self.biography,
            "genres": [genre.to_dict() for genre in self.genres]
        }