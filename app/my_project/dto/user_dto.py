class UserDTO:
    def __init__(self, id, username, full_name, email, country, age, created_at):
        self.id = id
        self.username = username
        self.full_name = full_name
        self.email = email
        self.country = country
        self.age = age
        self.created_at = str(created_at) if created_at else None

    def to_dict(self):
        return {
            "id": self.id,
            "username": self.username,
            "full_name": self.full_name,
            "email": self.email,
            "country": self.country,
            "age": self.age,
            "created_at": self.created_at
        }