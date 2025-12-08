class ConcertDTO:
    def __init__(self, id, artist_id, location, concert_date, ticket_price):
        self.id = id
        self.artist_id = artist_id
        self.location = location
        self.concert_date = str(concert_date) if concert_date else None
        self.ticket_price = float(ticket_price) if ticket_price else None

    def to_dict(self):
        return {
            "id": self.id,
            "artist_id": self.artist_id,
            "location": self.location,
            "concert_date": self.concert_date,
            "ticket_price": self.ticket_price
        }