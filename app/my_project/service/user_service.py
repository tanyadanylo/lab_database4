from app.my_project.dao.user_dao import UserDAO
from app.my_project.dto.user_dto import UserDTO

class UserService:
    def __init__(self):
        self.user_dao = UserDAO()

    def _map_to_dto(self, user):
        return UserDTO(
            id=user.id,
            username=user.username,
            full_name=user.full_name,
            email=user.email,
            country=user.country,
            age=user.age,
            created_at=user.created_at
        )

    def find_all_users(self):
        all_users_domain = self.user_dao.find_all()
        return [self._map_to_dto(user) for user in all_users_domain]

    def find_user_by_id(self, user_id):
        user = self.user_dao.find_by_id(user_id)
        if user:
            return self._map_to_dto(user)
        return None

    def create_user(self, user_data):
        new_id = self.user_dao.create(user_data)
        if new_id:
            new_user = self.user_dao.find_by_id(new_id)
            return self._map_to_dto(new_user)
        return None

    def update_user(self, user_id, user_data):
        success = self.user_dao.update(user_id, user_data)
        if success:
            updated_user = self.user_dao.find_by_id(user_id)
            return self._map_to_dto(updated_user)
        return None

    def delete_user(self, user_id):
        return self.user_dao.delete(user_id)
    
    def get_user_statistics(self):
        return self.user_dao.get_stats()
    
    def create_random_user_tables(self):
        return self.user_dao.split_users_with_cursor()