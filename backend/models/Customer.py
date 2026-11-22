from backend.configs.config import db


class Customer(db.Model):
    __tablename__ = "customers"

    customer_id = db.Column(db.Integer, primary_key=True)
    first_name = db.Column(db.String(20), nullable=False)
    last_name = db.Column(db.String(20), nullable=False)
    referral_id = db.Column(db.Integer, unique=True, nullable=False)
    email = db.Column(db.String(50), unique=True, nullable=False)

    def __init__(
        self,
        # customer_id: int,
        first_name: str,
        last_name: str,
        referral_id: int,
        email: str,
    ):
        # self.customer_id = customer_id
        self.first_name = first_name
        self.last_name = last_name
        self.referral_id = referral_id
        self.email = email

    def to_dict(self):
        return {
            "customer_id": self.customer_id,
            "first_name": self.first_name,
            "last_name": self.last_name,
            "referral_id": self.referral_id,
            "email": self.email,
        }
