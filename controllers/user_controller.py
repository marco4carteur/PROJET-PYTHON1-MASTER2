from models.user import User


class UserController:

    @staticmethod
    def login(username, password):
        return User.authenticate(username, password)

    @staticmethod
    def create_user(username, password, role, email):
        return User.create(username, password, role, email)

    @staticmethod
    def list_users():
        return User.get_all()

    @staticmethod
    def deactivate_user(user_id):
        return User.set_active(user_id, False)

    @staticmethod
    def activate_user(user_id):
        return User.set_active(user_id, True)
