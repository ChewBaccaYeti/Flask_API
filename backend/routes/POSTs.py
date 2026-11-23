from configs.config import app, db
from flask import jsonify, request
from models.Customer import Customer
from models.Employee import Employee
from models.Product import Product
from models.Transaction import Transaction


# employees
@app.route("/create_employee", methods=["POST"])
def create_employee():
    data = request.get_json()

    new_employee = Employee(
        first_name=data["first_name"],
        last_name=data["last_name"],
        email=data["email"],
        telephone=data["telephone"],
        hire_date=data["hire_date"],
        hourly_pay=data["hourly_pay"],
        job=data["job"],
    )

    db.session.add(new_employee)
    db.session.commit()

    return jsonify(new_employee.to_dict()), 201


# customers
@app.route("/create_customer", methods=["POST"])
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


# products
@app.route("/create_product", methods=["POST"])
def create_product():
    data = request.get_json()

    product_name = data.get("product_name")
    product_price = data.get("product_price")
    if not product_name or not product_price:
        return (jsonify({"message": "*NO PRODUCT DATA PROVIDED*"}), 400)

    new_product = Product(
        product_name=product_name,
        product_price=product_price,
    )
    try:
        db.session.add(new_product)
        db.session.commit()
    except Exception as err:
        return jsonify({"message": str(err)}), 400

    return jsonify({"message": "*NEW PRODUCT CREATED*"}, new_product.to_json()), 201


# transactions
@app.route("/create_transaction", methods=["POST"])
def create_transaction():
    data = request.get_json()

    amount = data.get("amount")
    date = data.get("date")
    customer_id = data.customer_id("customer_id")
    if not amount or not date or not customer_id:
        return (jsonify({"message": "*NO TRANSACTION DATA PROVIDED*"}), 400)

    new_transaction = Transaction(
        amount=amount,
        date=date,
        customer_id=customer_id,
    )
    try:
        db.session.add(new_transaction)
        db.session.commit()
    except Exception as err:
        return jsonify({"message": str(err)}), 400

    return jsonify({"message": "*NEW TRANSACTION CREATED*"}, new_transaction.to_json()), 201