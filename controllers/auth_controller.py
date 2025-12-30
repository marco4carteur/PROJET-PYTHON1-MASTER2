# auth_controller.py - Module Master level

from database.connection import get_connection
from utils.security import check_password

class AuthController:
    @staticmethod
    def login(username, password):
        db = get_connection()
        cursor = db.cursor(dictionary=True)

        cursor.execute(
            "SELECT * FROM users WHERE username = %s",
            (username,)
        )
        user = cursor.fetchone()

        cursor.close()
        db.close()

        if user and check_password(password, user["password_hash"]):
            return user
        return None

