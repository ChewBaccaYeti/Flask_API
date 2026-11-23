from configs.config import app
from flask import jsonify
from models.Customer import Customer
from models.Employee import Employee
from models.Product import Product
from models.Transaction import Transaction


# employees
@app.route("/employees", methods=["GET"])
def get_employees():
    employees = Employee.query.all()
    return jsonify([employee.to_dict() for employee in employees]), 200


@app.route("/employees/<int:employee_id>", methods=["GET"])
def get_employee(employee_id):
    employee = Employee.query.get(employee_id)
    if employee:
        return jsonify(employee.to_dict())
    else:
        return jsonify({"error": "Employee not found"}), 404


# customers
@app.route("/customers", methods=["GET"])
def get_customers():
    customers = Customer.query.all()
    return jsonify([customer.to_dict() for customer in customers]), 200


@app.route("/customers/<int:customer_id>", methods=["GET"])
def get_customer(customer_id):
    customer = Customer.query.get(customer_id)
    if customer:
        return jsonify(customer.to_dict())
    else:
        return jsonify({"error": "Customer not found"}), 404


# products
@app.route("/products", methods=["GET"])
def get_products():
    products = Product.query.all()
    json_products = list(map(lambda pro: pro.to_json(), products))
    return jsonify({"products": json_products}), 200


@app.route("/products/<int:product_id>", methods=["GET"])
def get_product(product_id):
    product = Product.query.get(product_id)
    if product:
        return jsonify(product.to_json())
    else:
        return jsonify({"error": "Product not found"}), 404


# transactions
@app.route("/transactions", methods=["GET"])
def get_transactions():
    transactions = Transaction.query.all()
    json_transactions = list(map(lambda tran: tran.to_json(), transactions))
    return jsonify({"transactions": json_transactions}), 200


@app.route("/transactions/<int:transaction_id>", methods=["GET"])
def get_transaction(transaction_id):
    transaction = Product.query.get(transaction_id)
    if transaction:
        return jsonify(transaction.to_json())
    else:
        return jsonify({"error": "Transaction not found"}), 404
