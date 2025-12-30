from PyQt6 import uic
from PyQt6.QtWidgets import QMainWindow

from views.client_view import ClientsView
from views.product_view import ProductsView
from views.sale_view import SalesView


class MainWindow(QMainWindow):
    def __init__(self, user):
        super().__init__()
        uic.loadUi("views/ui/main_window.ui", self)
        self.user = user

        self.label_user.setText(
            f"Utilisateur : {user['username']} ({user['role']})"
        )

        self.btn_clients.clicked.connect(self.open_clients)
        self.btn_products.clicked.connect(self.open_products)
        self.btn_sales.clicked.connect(self.open_sales)

    def open_clients(self):
        self.win = ClientsView()
        self.win.show()

    def open_products(self):
        self.win = ProductsView()
        self.win.show()

    def open_sales(self):
        self.win = SalesView(self.user)
        self.win.show()
