from configs.config import db
from flask import Blueprint, jsonify, request
from models.Employee import Employee

employees_bp = Blueprint("employees", __name__)


# employees
@employees_bp.route("/employees", methods=["GET"])
def get_employees():
    employees = Employee.query.all()
    return jsonify([employee.to_dict() for employee in employees]), 200


@employees_bp.route("/employees/<int:employee_id>", methods=["GET"])
def get_employee(employee_id):
    employee = Employee.query.get(employee_id)
    if employee:
        return jsonify(employee.to_dict())
    else:
        return jsonify({"error": "Employee not found"}), 404


@employees_bp.route("/create_employee", methods=["POST"])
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


@employees_bp.route("/update_employee/<int:employee_id>", methods=["PATCH"])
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


@employees_bp.route("/delete_employee/<int:employee_id>", methods=["DELETE"])
def delete_employee(employee_id):
    employee = Employee.query.get(employee_id)
    if employee:
        db.session.delete(employee)
        db.session.commit()

        return jsonify({"message": "Employee was deleted."}), 200
    else:
        return jsonify({"error": "Employee not found."}), 404
