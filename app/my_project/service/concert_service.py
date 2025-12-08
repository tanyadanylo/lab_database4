from app.my_project.dao.concert_dao import ConcertDAO
from app.my_project.dto.concert_dto import ConcertDTO

class ConcertService:
    def __init__(self):
        self.concert_dao = ConcertDAO()

    def _map_to_dto(self, concert):
        return ConcertDTO(concert.id, concert.artist_id, concert.location, concert.concert_date, concert.ticket_price)

    def find_all_concerts(self):
        return [self._map_to_dto(c) for c in self.concert_dao.find_all()]

    def create_concert(self, data):
        # Якщо DAO викине помилку тригера, вона полетить у контролер
        new_id = self.concert_dao.create(data)
        # Для спрощення повертаємо просто ID
        return new_id