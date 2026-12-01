from configs.config import db
from flask import Blueprint, jsonify, request
from models.Customer import Customer

customers_bp = Blueprint("customers", __name__)


# customers
@customers_bp.route("/customers", methods=["GET"])
def get_customers():
    customers = Customer.query.all()
    return jsonify([customer.to_dict() for customer in customers]), 200


@customers_bp.route("/customers/<int:customer_id>", methods=["GET"])
def get_customer(customer_id):
    customer = Customer.query.get(customer_id)
    if customer:
        return jsonify(customer.to_dict())
    else:
        return jsonify({"error": "Customer not found"}), 404


@customers_bp.route("/create_customer", methods=["POST"])
def create_customer():
    data = request.get_json()

    new_customer = Customer(
        first_name=data["first_name"],
        last_name=data["last_name"],
        referral_id=data["referral_id"],
        email=data["email"],
    )

    db.session.add(new_customer)
    db.session.commit()

    return jsonify(new_customer.to_dict()), 201


@customers_bp.route("/update_customer/<int:customer_id>", methods=["PATCH"])
def update_customer(customer_id):
    customer = Customer.query.get(customer_id)
    if not customer:
        return ({"message": "*CUSTOMER NOT FOUND*"}), 400

    data = request.get_json()
    if customer:
        customer.first_name = data.get("first_name", customer.first_name)
        customer.last_name = data.get("last_name", customer.last_name)
        customer.referral_id = data.get("referral_id", customer.referral_id)
        customer.email = data.get("email", customer.email)

        db.session.commit()
        return jsonify(customer.to_dict())
    else:
        return jsonify({"error": "Customer not found"}), 404


@customers_bp.route("/delete_customer/<int:customer_id>", methods=["DELETE"])
def delete_customer(customer_id):
    customer = Customer.query.get(customer_id)
    if customer:
        db.session.delete(customer)
        db.session.commit()

        return jsonify({"message": "Customer was deleted."})
    else:
        return jsonify({"error": "Customer not found."}), 404
