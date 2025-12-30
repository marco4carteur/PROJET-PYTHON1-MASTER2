from PyQt6 import uic
from PyQt6.QtWidgets import QMainWindow, QTableWidgetItem

from controllers.product_controller import ProductController


class ProductsView(QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi("views/ui/products.ui", self)
        self.load_products()

    def load_products(self):
        self.table_products.setRowCount(0)
        produits = ProductController.list_products()

        for r, p in enumerate(produits):
            self.table_products.insertRow(r)
            self.table_products.setItem(r, 0, QTableWidgetItem(p["nom"]))
            self.table_products.setItem(r, 1, QTableWidgetItem(str(p["prix_vente"])))
            self.table_products.setItem(r, 2, QTableWidgetItem(str(p["stock_actuel"])))
