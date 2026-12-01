from datetime import datetime, timezone

from configs.config import db
from sqlalchemy import ForeignKey


class Transaction(db.Model):
    __tablename__ = "transactions"

    transaction_id = db.Column(db.Integer, primary_key=True)
    amount = db.Column(db.Float, nullable=True)
    date = db.Column(
        db.DateTime, nullable=False, default=lambda: datetime.now(timezone.utc)
    )
    customer_id = db.Column(
        db.Integer, ForeignKey("customers.customer_id"), nullable=True
    )

    # constructor
    def __init__(
        self,
        # transaction_id: int,
        amount: float,
        date: datetime,
        customer_id: int,
    ):
        # self.transaction_id = transaction_id
        self.amount = amount
        self.date = date
        self.customer_id = customer_id

    def to_json(self):
        return {
            "transaction_id": self.transaction_id,
            "amount": self.amount,
            "date": self.date,
            "customer_id": self.customer_id,
        }
