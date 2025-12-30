from PyQt6 import uic
from PyQt6.QtWidgets import QWidget
from controllers.user_controller import UserController
from views.main_window import MainWindow


class LoginView(QWidget):
    def __init__(self):
        super().__init__()
        uic.loadUi("views/ui/login.ui", self)

        self.login_button.clicked.connect(self.login)

    def login(self):
        username = self.username_input.text().strip()
        password = self.password_input.text().strip()

        user = UserController.login(username, password)

        if user:
            # Ouvrir la fenêtre principale
            self.main_window = MainWindow(user)
            self.main_window.show()

            # Fermer la fenêtre de login
            self.close()
        else:
            self.error_label.setText("Identifiants incorrects")
