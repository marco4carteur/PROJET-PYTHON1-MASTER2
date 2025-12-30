from database.connection import get_connection


class Category:
    """
    Modèle Category – Gestion des catégories de produits
    """

    @staticmethod
    def create(nom, description=None):
        db = get_connection()
        if not db:
            return False

        cursor = db.cursor()
        try:
            cursor.execute(
                "INSERT INTO categories (nom, description) VALUES (%s, %s)",
                (nom, description)
            )
            db.commit()
            return True
        except Exception as e:
            print("Erreur création catégorie :", e)
            db.rollback()
            return False
        finally:
            cursor.close()
            db.close()

    @staticmethod
    def get_all():
        db = get_connection()
        if not db:
            return []

        cursor = db.cursor(dictionary=True)
        cursor.execute("SELECT id, nom, description FROM categories ORDER BY nom")
        data = cursor.fetchall()

        cursor.close()
        db.close()
        return data

    @staticmethod
    def get_by_id(category_id):
        db = get_connection()
        if not db:
            return None

        cursor = db.cursor(dictionary=True)
        cursor.execute(
            "SELECT id, nom, description FROM categories WHERE id=%s",
            (category_id,)
        )
        data = cursor.fetchone()

        cursor.close()
        db.close()
        return data
