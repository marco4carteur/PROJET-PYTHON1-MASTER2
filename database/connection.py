import mysql.connector
from mysql.connector import Error
import os
from dotenv import load_dotenv

# Charger les variables d'environnement
load_dotenv()

DB_CONFIG = {
    "host": os.getenv("DB_HOST", "localhost"),
    "user": os.getenv("DB_USER", "appuser"),
    "password": os.getenv("DB_PASSWORD", "app123"),
    "database": os.getenv("DB_NAME", "gestion_commerciale"),
    "port": int(os.getenv("DB_PORT", 3306)),
    "autocommit": True
}


def get_connection():
    """
    Retourne une connexion MySQL active
    """
    try:
        conn = mysql.connector.connect(**DB_CONFIG)
        if conn.is_connected():
            return conn
    except Error as e:
        print(f"[DB ERROR] {e}")
        return None
