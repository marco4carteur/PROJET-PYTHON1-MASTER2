from database.connection import get_connection


class Product:
    """
    Modèle Product – Gestion des produits et du stock
    """

    # =========================
    # LISTE DES PRODUITS
    # =========================
    @staticmethod
    def get_all():
        db = get_connection()
        if not db:
            return []

        cursor = db.cursor(dictionary=True)

        cursor.execute("""
            SELECT
                p.id,
                p.nom,
                c.nom AS categorie,
                p.prix_achat,
                p.prix_vente,
                (p.prix_vente - p.prix_achat) AS marge,
                p.stock_actuel,
                p.stock_min
            FROM produits p
            JOIN categories c ON p.category_id = c.id
            ORDER BY p.nom
        """)

        produits = cursor.fetchall()
        cursor.close()
        db.close()

        return produits

    # =========================
    # CRÉATION PRODUIT
    # =========================
    @staticmethod
    def create(category_id, nom, prix_achat, prix_vente, stock_min=5):
        db = get_connection()
        if not db:
            return False

        cursor = db.cursor()

        try:
            cursor.execute("""
                INSERT INTO produits
                (category_id, nom, prix_achat, prix_vente, stock_min, stock_actuel)
                VALUES (%s, %s, %s, %s, %s, 0)
            """, (category_id, nom, prix_achat, prix_vente, stock_min))

            db.commit()
            return True

        except Exception as e:
            print("Erreur création produit :", e)
            db.rollback()
            return False
        finally:
            cursor.close()
            db.close()

    # =========================
    # PRODUIT PAR ID
    # =========================
    @staticmethod
    def get_by_id(product_id):
        db = get_connection()
        if not db:
            return None

        cursor = db.cursor(dictionary=True)

        cursor.execute("""
            SELECT *
            FROM produits
            WHERE id = %s
        """, (product_id,))

        produit = cursor.fetchone()
        cursor.close()
        db.close()

        return produit

    # =========================
    # MISE À JOUR PRODUIT
    # =========================
    @staticmethod
    def update(product_id, category_id, nom, prix_achat, prix_vente, stock_min):
        db = get_connection()
        if not db:
            return False

        cursor = db.cursor()

        try:
            cursor.execute("""
                UPDATE produits
                SET category_id=%s,
                    nom=%s,
                    prix_achat=%s,
                    prix_vente=%s,
                    stock_min=%s
                WHERE id=%s
            """, (category_id, nom, prix_achat, prix_vente, stock_min, product_id))

            db.commit()
            return True

        except Exception as e:
            print("Erreur mise à jour produit :", e)
            db.rollback()
            return False
        finally:
            cursor.close()
            db.close()

    # =========================
    # SUPPRESSION PRODUIT
    # =========================
    @staticmethod
    def delete(product_id):
        db = get_connection()
        if not db:
            return False

        cursor = db.cursor()

        try:
            cursor.execute("""
                DELETE FROM produits
                WHERE id = %s
            """, (product_id,))
            db.commit()
            return True

        except Exception as e:
            print("Erreur suppression produit :", e)
            db.rollback()
            return False
        finally:
            cursor.close()
            db.close()

    # =========================
    # ALERTES STOCK
    # =========================
    @staticmethod
    def get_stock_alerts():
        db = get_connection()
        if not db:
            return []

        cursor = db.cursor(dictionary=True)

        cursor.execute("""
            SELECT
                p.id,
                p.nom,
                c.nom AS categorie,
                p.stock_actuel,
                p.stock_min
            FROM produits p
            JOIN categories c ON p.category_id = c.id
            WHERE p.stock_actuel <= p.stock_min
        """)

        alertes = cursor.fetchall()
        cursor.close()
        db.close()

        return alertes

    # =========================
    # MOUVEMENTS DE STOCK
    # =========================
    @staticmethod
    def add_stock_movement(produit_id, user_id, type_mvt, quantite, description=""):
        db = get_connection()
        if not db:
            return False

        cursor = db.cursor()

        try:
            cursor.execute("""
                INSERT INTO mouvements_stock
                (produit_id, user_id, type, quantite, description)
                VALUES (%s, %s, %s, %s, %s)
            """, (produit_id, user_id, type_mvt, quantite, description))

            # Ajustement stock manuel (hors vente)
            if type_mvt in ("entree", "sortie", "ajustement"):
                sign = 1 if type_mvt == "entree" else -1
                cursor.execute("""
                    UPDATE produits
                    SET stock_actuel = stock_actuel + (%s * %s)
                    WHERE id = %s
                """, (sign, quantite, produit_id))

            db.commit()
            return True

        except Exception as e:
            print("Erreur mouvement stock :", e)
            db.rollback()
            return False
        finally:
            cursor.close()
            db.close()

