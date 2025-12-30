from PyQt6 import uic
from PyQt6.QtWidgets import (
    QMainWindow,
    QMessageBox,
    QTableWidgetItem
)

from controllers.sale_controller import SaleController
from controllers.client_controller import ClientController
from controllers.product_controller import ProductController


class SalesView(QMainWindow):

    def __init__(self, user):
        super().__init__()
        uic.loadUi("views/ui/sales.ui", self)

        self.user = user
        

        # Chargement initial
        self.load_clients()
        self.load_products()
        self.load_sales()

        # Actions
        self.btn_add_sale.clicked.connect(self.create_sale)

    # =========================
    # Chargement données
    # =========================
    def load_clients(self):
        self.combo_client.clear()
        clients = ClientController.get_all_clients()

        for c in clients:
            self.combo_client.addItem(
                f"{c['nom']} {c['prenom']}",
                c["id"]
            )

    def load_products(self):
        self.combo_product.clear()
        produits = ProductController.list_products()

        for p in produits:
            label = f"{p['nom']} (Stock: {p['stock_actuel']})"
            self.combo_product.addItem(label, p)

    def load_sales(self):
        self.table_sales.setRowCount(0)
        ventes = SaleController.list_sales()

        for r, v in enumerate(ventes):
            self.table_sales.insertRow(r)

            self.table_sales.setItem(r, 0, QTableWidgetItem(v["numero_facture"]))
            self.table_sales.setItem(r, 1, QTableWidgetItem(v["client"]))
            self.table_sales.setItem(r, 2, QTableWidgetItem(v["vendeur"]))
            self.table_sales.setItem(r, 3, QTableWidgetItem(str(v["montant_total"])))
            self.table_sales.setItem(r, 4, QTableWidgetItem(v["statut"]))

    # =========================
    # Création vente
    # =========================
    def create_sale(self):
        client_id = self.combo_client.currentData()
        produit = self.combo_product.currentData()
        quantite = self.spin_quantite.value()

        if not client_id:
            QMessageBox.warning(self, "Erreur", "Veuillez sélectionner un client")
            return

        if not produit:
            QMessageBox.warning(self, "Erreur", "Veuillez sélectionner un produit")
            return

        if quantite <= 0:
            QMessageBox.warning(self, "Erreur", "Quantité invalide")
            return

        if quantite > produit["stock_actuel"]:
            QMessageBox.warning(
                self,
                "Stock insuffisant",
                f"Stock disponible : {produit['stock_actuel']}"
            )
            return

        produits = [{
            "produit_id": produit["id"],
            "quantite": quantite,
            "prix": produit["prix_vente"]
        }]

        vente_id = SaleController.create_sale(
            client_id=client_id,
            user_id=self.user["id"],
            produits=produits
        )

        if vente_id:
            QMessageBox.information(
                self,
                "Succès",
                "Vente enregistrée avec succès"
            )
            self.load_products()
            self.load_sales()
        else:
            QMessageBox.critical(
                self,
                "Erreur",
                "Échec de l'enregistrement de la vente"
            )

