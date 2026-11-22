from flask import jsonify, request

from backend.configs.config import app, db
from backend.models.Customer import Customer
from backend.models.Employee import Employee
from backend.models.Product import Product


@app.route("/products", methods=["POST"])
def create_product():
    data = request.get_json()

    new_product = Product(
        product_name=data["first_name"],
        product_price=data["last_name"],
    )

    db.session.add(new_product)
    db.session.commit()

    return jsonify(new_product.to_json()), 201


@app.route("/employees", methods=["POST"])
def create_employee():
    data = request.get_json()

    new_employee = Employee(
        first_name=data["first_name"],
        last_name=data["last_name"],
        email=data["email"],
        telephone=data["telephone"],
        hourly_pay=data["hourly_pay"],
        job=data["job"],
    )

    db.session.add(new_employee)
    db.session.commit()

    return jsonify(new_employee.to_dict()), 201


@app.route("/customers", methods=["POST"])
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
