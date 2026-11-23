from configs.config import db


class Product(db.Model):
    __tablename__ = "products"

    product_id = db.Column(db.Integer, primary_key=True)
    product_name = db.Column(db.String(25), unique=True, nullable=False)
    product_price = db.Column(db.Float, unique=False, nullable=True)

    def __init__(
        self,
        product_name: str,
        product_price: float,
    ):
        self.product_name = product_name
        self.product_price = product_price

    def to_json(self):
        return {
            "product_id": self.product_id,
            "product_name": self.product_name,
            "product_price": self.product_price,
        }
