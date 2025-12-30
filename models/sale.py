from database.connection import get_connection
from datetime import datetime


class Sale:
    """
    Modèle Sale – Gestion complète des ventes et paiements
    """

    # =========================
    # GÉNÉRATION NUMÉRO FACTURE
    # =========================
    @staticmethod
    def generate_invoice_number():
        return f"FAC-{datetime.now().strftime('%Y%m%d%H%M%S')}"

    # =========================
    # CRÉATION VENTE
    # =========================
    @staticmethod
    def create(client_id, user_id, notes=None):
        db = get_connection()
        if not db:
            return None

        cursor = db.cursor()

        numero_facture = Sale.generate_invoice_number()

        try:
            cursor.execute("""
                INSERT INTO ventes
                (numero_facture, client_id, user_id, montant_total, montant_paye, statut, notes)
                VALUES (%s, %s, %s, 0, 0, 'en_cours', %s)
            """, (numero_facture, client_id, user_id, notes))

            vente_id = cursor.lastrowid
            db.commit()
            return vente_id

        except Exception as e:
            print("Erreur création vente :", e)
            db.rollback()
            return None
        finally:
            cursor.close()
            db.close()

    # =========================
    # AJOUT PRODUIT À LA VENTE
    # =========================
    @staticmethod
    def add_detail(vente_id, produit_id, quantite, prix_unitaire):
        """
        Le stock est mis à jour par le TRIGGER SQL
        """
        db = get_connection()
        if not db:
            return False

        cursor = db.cursor()

        try:
            cursor.execute("""
                INSERT INTO ventes_details
                (vente_id, produit_id, quantite, prix_unitaire)
                VALUES (%s, %s, %s, %s)
            """, (vente_id, produit_id, quantite, prix_unitaire))

            db.commit()
            return True

        except Exception as e:
            print("Erreur ajout produit vente :", e)
            db.rollback()
            return False
        finally:
            cursor.close()
            db.close()

    # =========================
    # RECALCUL TOTAL VENTE
    # =========================
    @staticmethod
    def update_total(vente_id):
        db = get_connection()
        if not db:
            return False

        cursor = db.cursor()

        try:
            cursor.execute("""
                UPDATE ventes
                SET montant_total = (
                    SELECT IFNULL(SUM(sous_total), 0)
                    FROM ventes_details
                    WHERE vente_id = %s
                )
                WHERE id = %s
            """, (vente_id, vente_id))

            db.commit()
            return True

        except Exception as e:
            print("Erreur mise à jour total vente :", e)
            db.rollback()
            return False
        finally:
            cursor.close()
            db.close()

    # =========================
    # ENREGISTRER PAIEMENT
    # =========================
    @staticmethod
    def add_payment(vente_id, montant):
        db = get_connection()
        if not db:
            return False

        cursor = db.cursor()

        try:
            cursor.execute("""
                UPDATE ventes
                SET montant_paye = montant_paye + %s
                WHERE id = %s
            """, (montant, vente_id))

            # Mise à jour statut
            cursor.execute("""
                UPDATE ventes
                SET statut =
                    CASE
                        WHEN montant_paye >= montant_total THEN 'payee'
                        WHEN montant_paye > 0 THEN 'partielle'
                        ELSE 'en_cours'
                    END
                WHERE id = %s
            """, (vente_id,))

            db.commit()
            return True

        except Exception as e:
            print("Erreur paiement vente :", e)
            db.rollback()
            return False
        finally:
            cursor.close()
            db.close()

    # =========================
    # LISTE DES VENTES
    # =========================
    @staticmethod
    def get_all():
        db = get_connection()
        if not db:
            return []

        cursor = db.cursor(dictionary=True)

        cursor.execute("""
            SELECT
                v.id,
                v.numero_facture,
                CONCAT(c.nom, ' ', c.prenom) AS client,
                u.username AS vendeur,
                v.date_vente,
                v.montant_total,
                v.montant_paye,
                v.montant_reste,
                v.statut
            FROM ventes v
            JOIN clients c ON v.client_id = c.id
            JOIN users u ON v.user_id = u.id
            ORDER BY v.date_vente DESC
        """)

        ventes = cursor.fetchall()
        cursor.close()
        db.close()

        return ventes

    # =========================
    # DÉTAIL D'UNE VENTE
    # =========================
    @staticmethod
    def get_details(vente_id):
        db = get_connection()
        if not db:
            return []

        cursor = db.cursor(dictionary=True)

        cursor.execute("""
            SELECT
                p.nom,
                d.quantite,
                d.prix_unitaire,
                d.sous_total
            FROM ventes_details d
            JOIN produits p ON d.produit_id = p.id
            WHERE d.vente_id = %s
        """, (vente_id,))

        details = cursor.fetchall()
        cursor.close()
        db.close()

        return details

    @staticmethod
    def add_payment(vente_id, montant):
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO paiements (vente_id, montant)
            VALUES (%s, %s)
        """, (vente_id, montant))

        # Mise à jour statut vente
        cursor.execute("""
            UPDATE ventes
            SET statut = 'PAYEE'
            WHERE id = %s
        """, (vente_id,))

        conn.commit()
        cursor.close()
        conn.close()
        return True

