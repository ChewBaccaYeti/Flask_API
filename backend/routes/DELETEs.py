from configs.config import app, db
from flask import jsonify
from models.Customer import Customer
from models.Employee import Employee
from models.Product import Product
from models.Transaction import Transaction


# employees
@app.route("/delete_employee/<int:employee_id>", methods=["DELETE"])
def delete_employee(employee_id):
    employee = Employee.query.get(employee_id)
    if employee:
        db.session.delete(employee)
        db.session.commit()

        return jsonify({"message": "Employee was deleted."}), 200
    else:
        return jsonify({"error": "Employee not found."}), 404


# customers
@app.route("/delete_customer/<int:customer_id>", methods=["DELETE"])
def delete_customer(customer_id):
    customer = Customer.query.get(customer_id)
    if customer:
        db.session.delete(customer)
        db.session.commit()

        return jsonify({"message": "Customer was deleted."})
    else:
        return jsonify({"error": "Customer not found."}), 404


# products
@app.route("/delete_product/<int:product_id>", methods=["DELETE"])
def delete_product(product_id):
    product = Product.query.get(product_id)

    if not product:
        return ({"message": "*PRODUCT NOT FOUND*"}), 400

    db.session.delete(product)
    db.session.commit()

    return jsonify({"message": "*PRODUCT DELETED*"}), 200


# transactions
@app.route("/delete_transaction/<int:transaction_id>", methods=["DELETE"])
def delete_transaction(transaction_id):
    transaction = Transaction.query.get(transaction_id)

    if not transaction:
        return ({"message": "*TRANSACTION NOT FOUND*"}), 400

    db.session.delete(transaction)
    db.session.commit()

    return jsonify({"message": "*TRANSACTION DELETED*"}), 200
