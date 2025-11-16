class AlbumDTO:
  
    def __init__(self, id, title, artist_id, label_id, release_year, total_tracks):
        self.id = id
        self.title = title
        self.artist_id = artist_id
        self.label_id = label_id
        self.release_year = release_year
        self.total_tracks = total_tracks
    
    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "artist_id": self.artist_id,
            "label_id": self.label_id,
            "release_year": self.release_year,
            "total_tracks": self.total_tracks
        }