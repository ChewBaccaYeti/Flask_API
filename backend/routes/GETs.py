from flask import jsonify

from backend.configs.config import app
from backend.models.Customer import Customer
from backend.models.Employee import Employee
from backend.models.Product import Product


# products
@app.route("/products", methods=["GET"])
def get_products():
    products = Product.query.all()
    json_products = list(map(lambda x: x.to_json(), products))
    return jsonify({"contacts": json_products}), 200


@app.route("/products/<int:product_id>", methods=["GET"])
def get_product(product_id):
    product = Product.query.get(product_id)
    if product:
        return jsonify(product.to_json())
    else:
        return jsonify({"error": "Customer not found"}), 404


# employees
@app.route("/employees", methods=["GET"])
def get_employees():
    employees = Employee.query.all()
    return jsonify([employee.to_dict() for employee in employees])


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
    return jsonify([customer.to_dict() for customer in customers])


@app.route("/customers/<int:customer_id>", methods=["GET"])
def get_customer(customer_id):
    customer = Customer.query.get(customer_id)
    if customer:
        return jsonify(customer.to_dict())
    else:
        return jsonify({"error": "Customer not found"}), 404
