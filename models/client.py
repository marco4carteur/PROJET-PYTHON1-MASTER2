from database.connection import get_connection


class Client:
    """
    Modèle Client – Gestion des clients
    Aligné avec le schéma SQL (MASTER)
    """

    def __init__(
        self,
        id,
        nom,
        prenom,
        telephone=None,
        email=None,
        adresse=None,
        ville=None,
        code_postal=None
    ):
        self.id = id
        self.nom = nom
        self.prenom = prenom
        self.telephone = telephone
        self.email = email
        self.adresse = adresse
        self.ville = ville
        self.code_postal = code_postal

    def to_dict(self):
        return {
            "id": self.id,
            "nom": self.nom,
            "prenom": self.prenom,
            "telephone": self.telephone,
            "email": self.email,
            "adresse": self.adresse,
            "ville": self.ville,
            "code_postal": self.code_postal
        }

    # =========================
    # CRÉATION CLIENT
    # =========================
    @staticmethod
    def create(
        nom,
        prenom,
        telephone=None,
        email=None,
        adresse=None,
        ville=None,
        code_postal=None
    ):
        db = get_connection()
        if not db:
            return False

        cursor = db.cursor()
        query = """
            INSERT INTO clients
            (nom, prenom, telephone, email, adresse, ville, code_postal)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        """

        try:
            cursor.execute(
                query,
                (nom, prenom, telephone, email, adresse, ville, code_postal)
            )
            db.commit()
            return True
        except Exception as e:
            print("Erreur création client :", e)
            db.rollback()
            return False
        finally:
            cursor.close()
            db.close()

    # =========================
    # LISTE DES CLIENTS
    # =========================
    @staticmethod
    def get_all():
        db = get_connection()
        if not db:
            return []

        cursor = db.cursor(dictionary=True)
        cursor.execute("""
            SELECT
                id, nom, prenom, telephone, email,
                adresse, ville, code_postal
            FROM clients
            ORDER BY nom, prenom
        """)
        clients = cursor.fetchall()

        cursor.close()
        db.close()
        return clients

    # =========================
    # CLIENT PAR ID
    # =========================
    @staticmethod
    def get_by_id(client_id):
        db = get_connection()
        if not db:
            return None

        cursor = db.cursor(dictionary=True)
        cursor.execute("""
            SELECT
                id, nom, prenom, telephone, email,
                adresse, ville, code_postal
            FROM clients
            WHERE id = %s
        """, (client_id,))
        client = cursor.fetchone()

        cursor.close()
        db.close()
        return client

    # =========================
    # RECHERCHE CLIENT
    # =========================
    @staticmethod
    def search(keyword):
        db = get_connection()
        if not db:
            return []

        cursor = db.cursor(dictionary=True)
        cursor.execute("""
            SELECT
                id, nom, prenom, telephone, email
            FROM clients
            WHERE nom LIKE %s
               OR prenom LIKE %s
               OR telephone LIKE %s
               OR email LIKE %s
        """, (f"%{keyword}%",) * 4)

        results = cursor.fetchall()
        cursor.close()
        db.close()
        return results

    # =========================
    # MISE À JOUR CLIENT
    # =========================
    @staticmethod
    def update(
        client_id,
        nom,
        prenom,
        telephone,
        email,
        adresse,
        ville,
        code_postal
    ):
        db = get_connection()
        if not db:
            return False

        cursor = db.cursor()
        query = """
            UPDATE clients
            SET nom=%s,
                prenom=%s,
                telephone=%s,
                email=%s,
                adresse=%s,
                ville=%s,
                code_postal=%s
            WHERE id=%s
        """

        try:
            cursor.execute(
                query,
                (
                    nom,
                    prenom,
                    telephone,
                    email,
                    adresse,
                    ville,
                    code_postal,
                    client_id
                )
            )
            db.commit()
            return True
        except Exception as e:
            print("Erreur mise à jour client :", e)
            db.rollback()
            return False
        finally:
            cursor.close()
            db.close()

    # =========================
    # SUPPRESSION CLIENT (SÉCURISÉE)
    # =========================
    @staticmethod
    def delete(client_id):
        db = get_connection()
        if not db:
            return False, "Connexion base impossible"

        cursor = db.cursor()

        try:
            # Vérifier s’il existe des ventes
            cursor.execute(
                "SELECT COUNT(*) FROM ventes WHERE client_id = %s",
                (client_id,)
            )
            nb_ventes = cursor.fetchone()[0]

            if nb_ventes > 0:
                return False, "Client associé à des ventes"

            cursor.execute(
                "DELETE FROM clients WHERE id = %s",
                (client_id,)
            )
            db.commit()
            return True, "Client supprimé"
        except Exception as e:
            print("Erreur suppression client :", e)
            db.rollback()
            return False, str(e)
        finally:
            cursor.close()
            db.close()

    # =========================
    # HISTORIQUE DES ACHATS
    # =========================
    @staticmethod
    def get_purchase_history(client_id):
        db = get_connection()
        if not db:
            return []

        cursor = db.cursor(dictionary=True)
        cursor.execute("""
            SELECT
                numero_facture,
                date_vente,
                montant_total,
                statut
            FROM ventes
            WHERE client_id = %s
            ORDER BY date_vente DESC
        """, (client_id,))
        history = cursor.fetchall()

        cursor.close()
        db.close()
        return history

    # =========================
    # STATISTIQUES CLIENT
    # =========================
    @staticmethod
    def get_statistics(client_id):
        db = get_connection()
        if not db:
            return None

        cursor = db.cursor(dictionary=True)
        cursor.execute("""
            SELECT
                COUNT(*) AS nb_ventes,
                SUM(montant_total) AS chiffre_affaires,
                MAX(date_vente) AS derniere_vente
            FROM ventes
            WHERE client_id = %s
        """, (client_id,))
        stats = cursor.fetchone()

        cursor.close()
        db.close()
        return stats

