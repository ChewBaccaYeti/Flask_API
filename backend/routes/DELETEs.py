from flask import jsonify

from backend.configs.config import app, db
from backend.models.Product import Product
from backend.models.Employee import Employee
from backend.models.Customer import Customer


@app.route("delete_product/<int:product_id>", methods=["DELETE"])
def delete_product(product_id):
    product = Product.query.get(product_id)
    
    if not product:
        return ({"message": "*PRODUCT NOT FOUND*"}), 400
    
    db.session.delete(product)
    db.session.commit()
    
    return jsonify({"message": "*PRODUCT DELETED*"}), 200


@app.route("/employees/<int:employee_id>", methods=["DELETE"])
def delete_employee(employee_id):
    employee = Employee.query.get(employee_id)
    if employee:
        db.session.delete(employee)
        db.session.commit()

        return jsonify({"message": "Employee was deleted."}), 200
    else:
        return jsonify({"error": "Employee not found"}), 404


@app.route("/customers/<int:customer_id>", methods=["DELETE"])
def delete_customer(customer_id):
    customer = Customer.query.get(customer_id)
    if customer:
        db.session.delete(customer)
        db.session.commit()

        return jsonify({"message": "Customer was deleted."})
    else:
        return jsonify({"error": "Customer not found"}), 404