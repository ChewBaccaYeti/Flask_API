from configs.config import db
from flask import Blueprint, jsonify, request
from models.Customer import Customer
from models.Transaction import Transaction

transactions_bp = Blueprint("transactions", __name__)


# transactions
@transactions_bp.route("/transactions", methods=["GET"])
def get_transactions():
    transactions = Transaction.query.all()
    json_transactions = list(map(lambda tran: tran.to_json(), transactions))
    return jsonify({"transactions": json_transactions}), 200


@transactions_bp.route("/transactions/<int:transaction_id>", methods=["GET"])
def get_transaction(transaction_id):
    transaction = Transaction.query.get(
        transaction_id
    )  # switch to Product model if it throws an error
    if transaction:
        return jsonify(transaction.to_json())
    else:
        return jsonify({"error": "Transaction not found"}), 404


@transactions_bp.route("/create_transaction", methods=["POST"])
def create_transaction():
    data = request.get_json()

    amount = data.get("amount")
    date = data.get("date")
    customer_id = data.get("customer_id")
    if amount is None or not date or customer_id is None:
        return (jsonify({"message": "*NO TRANSACTION DATA PROVIDED*"}), 400)
    if not Customer.query.get(customer_id):
        return jsonify({"message": "Customer not found."}), 404

    new_transaction = Transaction(
        amount=amount,
        date=date,
        customer_id=customer_id,
    )
    try:
        db.session.add(new_transaction)
        db.session.commit()
    except Exception as err:
        db.session.rollback()
        return jsonify({"message": str(err)}), 400

    return (
        jsonify({"message": "*NEW TRANSACTION CREATED*"}, new_transaction.to_json()),
        201,
    )


@transactions_bp.route("/update_transaction/<int:transaction_id>", methods=["PATCH"])
def update_transaction(transaction_id):
    transaction = Transaction.query.get(transaction_id)
    if not transaction:
        return ({"message": "*TRANSACTION NOT FOUND*"}), 400

    data = request.get_json()
    if transaction:
        transaction.amount = data["amount", transaction.amount]
        transaction.date = data["date", transaction.date]
        transaction.customer_id = data["customer_id", transaction.customer_id]

        db.session.commit()
        return jsonify(transaction.to_json())
    else:
        return jsonify({"message": "*TRANSACTION CHANGED*"}), 201


@transactions_bp.route("/delete_transaction/<int:transaction_id>", methods=["DELETE"])
def delete_transaction(transaction_id):
    transaction = Transaction.query.get(transaction_id)

    if not transaction:
        return ({"message": "*TRANSACTION NOT FOUND*"}), 400

    db.session.delete(transaction)
    db.session.commit()

    return jsonify({"message": "*TRANSACTION DELETED*"}), 200
