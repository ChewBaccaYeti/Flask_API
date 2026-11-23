from flask import jsonify, request

from backend.configs.config import app, db
from backend.models.Customer import Customer
from backend.models.Employee import Employee
from backend.models.Product import Product


@app.route("/create_product", methods=["POST"])
def create_product():
    data = request.get_json()

    product_name = data.get("product_name")
    product_price = data.get("product_price")
    if not product_name or not product_price:
        return (
            jsonify({"message": "*NO PRODUCT DATA PROVIDED*"}),
            400
        )

    new_product = Product(
        product_name=product_name,
        product_price=product_price,
    )
    try:
        db.session.add(new_product)
        db.session.commit()
    except Exception as err:
        return jsonify({"message": str(err)}), 400

    return jsonify({"message": "*NEW PRODUCT CREATED*"},new_product.to_json()), 201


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
