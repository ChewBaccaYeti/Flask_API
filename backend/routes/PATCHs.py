from configs.config import app, db
from flask import jsonify, request
from models.Customer import Customer
from models.Employee import Employee
from models.Product import Product


@app.route("/update_product/<int:product_id>", methods=["PATCH"])
def update_product(product_id):
    product = Product.query.get(product_id)
    if not product:
        return ({"message": "*PRODUCT NOT FOUND*"}), 400

    data = request.get_json()
    if product:
        product.product_name = data["product_name", product.product_name]
        product.product_price = data["product_price", product.product_price]

        db.session.commit()
        return jsonify(product.to_json())
    else:
        return jsonify({"message": "*PRODUCT CHANGED*"}), 201


@app.route("/update_employee/<int:employee_id>", methods=["PATCH"])
def update_employee(employee_id):
    employee = Employee.query.get(employee_id)
    if not employee:
        return ({"message": "*EMPLOYEE NOT FOUND*"}), 400

    data = request.get_json()
    if employee:
        employee.first_name = data.get("first_name", employee.first_name)
        employee.last_name = data.get("last_name", employee.last_name)
        employee.email = data.get("email", employee.email)
        employee.telephone = data.get("telephone", employee.telephone)
        employee.hire_date = (data.get("hire_date", employee.hire_date),)
        employee.hourly_pay = data.get("hourly_pay", employee.hourly_pay)
        employee.job = data.get("job", employee.job)

        db.session.commit()
        return jsonify(employee.to_dict())
    else:
        return jsonify({"error": "Employee not found"}), 404


@app.route("/update_customer/<int:customer_id>", methods=["PATCH"])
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
