from models.client import Client


class ClientController:

    @staticmethod
    def get_all_clients():
        """
        Retourne la liste de tous les clients
        """
        return Client.get_all()

    @staticmethod
    def create_client(nom, prenom, telephone=None):
        """
        Crée un nouveau client
        """
        return Client.create(nom, prenom, telephone)
