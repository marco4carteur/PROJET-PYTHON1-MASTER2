from models.sale import Sale


class SaleController:
    """
    Contrôleur des ventes
    """

    @staticmethod
    def create_sale(client_id, user_id, produits, notes=None):
        """
        produits = [
            {
                "produit_id": int,
                "quantite": int,
                "prix": float
            }
        ]
        """

        # Création vente
        vente_id = Sale.create(
            client_id=client_id,
            user_id=user_id,
            notes=notes
        )

        if not vente_id:
            return None

        # Ajout des produits
        for p in produits:
            Sale.add_detail(
                vente_id=vente_id,
                produit_id=p["produit_id"],
                quantite=p["quantite"],
                prix_unitaire=p["prix"]
            )

        # Mise à jour du total
        Sale.update_total(vente_id)

        return vente_id

    @staticmethod
    def list_sales():
        return Sale.get_all()

    @staticmethod
    def get_sale_details(vente_id):
        return Sale.get_details(vente_id)

    @staticmethod
    def add_payment(vente_id, montant):
        return Sale.add_payment(vente_id, montant)

