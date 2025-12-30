from PyQt6 import uic
from PyQt6.QtWidgets import QMainWindow, QMessageBox, QTableWidgetItem

from controllers.client_controller import ClientController


class ClientsView(QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi("views/ui/clients.ui", self)

        # IMPORTANT
        self.table_clients.setColumnCount(3)

        self.btn_add.clicked.connect(self.add_client)
        self.load_clients()

    def load_clients(self):
        self.table_clients.setRowCount(0)
        clients = ClientController.get_all_clients()

        for r, c in enumerate(clients):
            self.table_clients.insertRow(r)
            self.table_clients.setItem(r, 0, QTableWidgetItem(c["nom"]))
            self.table_clients.setItem(r, 1, QTableWidgetItem(c["prenom"]))
            self.table_clients.setItem(r, 2, QTableWidgetItem(c.get("telephone", "")))

    def add_client(self):
        nom = self.input_nom.text().strip()
        prenom = self.input_prenom.text().strip()

        if not nom or not prenom:
            QMessageBox.warning(self, "Erreur", "Nom et prénom requis")
            return

        ClientController.create_client(nom, prenom)
        self.input_nom.clear()
        self.input_prenom.clear()
        self.load_clients()

