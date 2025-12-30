from database.connection import get_connection
from utils.security import hash_password, verify_password


class User:
    """
    Modèle User – Gestion des utilisateurs et authentification
    """

    def __init__(self, id, username, role, email, is_active):
        self.id = id
        self.username = username
        self.role = role
        self.email = email
        self.is_active = is_active

    def to_dict(self):
        return {
            "id": self.id,
            "username": self.username,
            "role": self.role,
            "email": self.email,
            "is_active": self.is_active
        }

    # =========================
    # AUTHENTIFICATION
    # =========================
    @staticmethod
    def authenticate(username: str, password: str):
        db = get_connection()
        if not db:
            return None

        cursor = db.cursor(dictionary=True)

        cursor.execute("""
            SELECT id, username, password_hash, role, email, is_active
            FROM users
            WHERE username = %s AND is_active = TRUE
        """, (username,))

        user = cursor.fetchone()
        cursor.close()
        db.close()

        if not user:
            return None

        if verify_password(password, user["password_hash"]):
            return User(
                user["id"],
                user["username"],
                user["role"],
                user["email"],
                user["is_active"]
            ).to_dict()

        return None

    # =========================
    # CRÉATION UTILISATEUR
    # =========================
    @staticmethod
    def create(username, password, role, email):
        db = get_connection()
        if not db:
            return False

        cursor = db.cursor()
        password_hashed = hash_password(password)

        try:
            cursor.execute("""
                INSERT INTO users (username, password_hash, role, email, is_active)
                VALUES (%s, %s, %s, %s, TRUE)
            """, (username, password_hashed, role, email))
            db.commit()
            return True
        except Exception as e:
            print("Erreur création utilisateur :", e)
            db.rollback()
            return False
        finally:
            cursor.close()
            db.close()

    # =========================
    # LISTE UTILISATEURS
    # =========================
    @staticmethod
    def get_all():
        db = get_connection()
        if not db:
            return []

        cursor = db.cursor(dictionary=True)

        cursor.execute("""
            SELECT id, username, role, email, is_active, created_at
            FROM users
            ORDER BY username
        """)

        users = cursor.fetchall()
        cursor.close()
        db.close()

        return users

    # =========================
    # UTILISATEUR PAR ID
    # =========================
    @staticmethod
    def get_by_id(user_id):
        db = get_connection()
        if not db:
            return None

        cursor = db.cursor(dictionary=True)

        cursor.execute("""
            SELECT id, username, role, email, is_active
            FROM users
            WHERE id = %s
        """, (user_id,))

        user = cursor.fetchone()
        cursor.close()
        db.close()

        return user

    # =========================
    # ACTIVATION / DÉSACTIVATION
    # =========================
    @staticmethod
    def set_active(user_id, active: bool):
        db = get_connection()
        if not db:
            return False

        cursor = db.cursor()

        try:
            cursor.execute("""
                UPDATE users
                SET is_active = %s
                WHERE id = %s
            """, (active, user_id))
            db.commit()
            return True
        except Exception as e:
            print("Erreur activation utilisateur :", e)
            db.rollback()
            return False
        finally:
            cursor.close()
            db.close()

