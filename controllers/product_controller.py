from models.product import Product


class ProductController:

    @staticmethod
    def create_product(category_id, nom, prix_achat, prix_vente, stock_min=5):
        return Product.create(
            category_id,
            nom,
            prix_achat,
            prix_vente,
            stock_min
        )

    @staticmethod
    def list_products():
        return Product.get_all()

    @staticmethod
    def get_stock_alerts():
        return Product.get_stock_alerts()
