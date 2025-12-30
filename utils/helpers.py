import bcrypt
from PyQt6.QtWidgets import QMessageBox

from datetime import datetime


def format_date(dt):
    if not dt:
        return ""
    return dt.strftime("%d/%m/%Y %H:%M")


def format_money(value):
    return f"{value:,.0f} FCFA"
######################

def hash_password(password: str) -> str:
    return bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()


def check_password(password: str, hashed: str) -> bool:
    return bcrypt.checkpw(password.encode(), hashed.encode())


def show_error(parent, message: str):
    QMessageBox.critical(parent, "Erreur", message)


def show_info(parent, message: str):
    QMessageBox.information(parent, "Information", message)
