import os
from datetime import datetime, timezone

from dotenv import load_dotenv
from flask import Flask, jsonify, render_template, request
from flask_sqlalchemy import (
    SQLAlchemy,
)  # ORM - Object Relational Mapping -> allow to connect to SQL DB

# Load environment variables from .env
load_dotenv()

app = Flask(__name__)

# Database configuration
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_HOST = os.getenv("DB_HOST", "127.0.0.1")
DB_PORT = os.getenv("DB_PORT", "3306")
DB_NAME = os.getenv("DB_NAME")

# create Database
app.config["SQLALCHEMY_DATABASE_URI"] = (
    f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
)

# creates DB instance
db = SQLAlchemy(app)


# Object
class Employee(db.Model):
    __tablename__ = "employees"

    employee_id = db.Column(db.Integer, primary_key=True)
    first_name = db.Column(db.String(20), nullable=False)
    last_name = db.Column(db.String(20), nullable=False)
    email = db.Column(db.String(20), unique=True, nullable=False)
    telephone = db.Column(db.String(20), unique=True, nullable=False)
    hire_date = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))
    hourly_pay = db.Column(db.Float, nullable=False)
    job = db.Column(db.String(25), nullable=False)

    # constructor
    def __init__(
        self,
        # employee_id: int,
        first_name: str,
        last_name: str,
        email: str,
        telephone: str,
        hire_date: datetime,
        hourly_pay: float,
        job: str,
    ):
        # self.employee_id = employee_id
        self.first_name = first_name
        self.last_name = last_name
        self.email = email
        self.telephone = telephone
        self.hire_date = hire_date
        self.hourly_pay = hourly_pay
        self.job = job

    def to_dict(self):
        return {
            "employee_id": self.employee_id,
            "first_name": self.first_name,
            "last_name": self.last_name,
            "email": self.email,
            "telephone": self.telephone,
            "hire_date": self.hire_date.isoformat() if self.hire_date else None,
            "hourly_pay": self.hourly_pay,
            "job": self.job,
        }


class Customer(db.Model):
    __tablename__ = "customers"

    customer_id = db.Column(db.Integer, primary_key=True)
    first_name = db.Column(db.String(20), nullable=False)
    last_name = db.Column(db.String(20), nullable=False)
    referral_id = db.Column(db.Integer, unique=True, nullable=False)
    email = db.Column(db.String(50), unique=True, nullable=False)

    def __init__(
        self,
        # customer_id: int,
        first_name: str,
        last_name: str,
        referral_id: int,
        email: str,
    ):
        # self.customer_id = customer_id
        self.first_name = first_name
        self.last_name = last_name
        self.referral_id = referral_id
        self.email = email

    def to_dict(self):
        return {
            "customer_id": self.customer_id,
            "first_name": self.first_name,
            "last_name": self.last_name,
            "referral_id": self.referral_id,
            "email": self.email,
        }


# create context & spin up DB
with app.app_context():
    db.create_all()


# create Routes
@app.route("/")  # decorator
def home():
    return render_template("header.html", username="Venedykt")


# employees
@app.route("/employees", methods=["GET"])
def get_employees():
    employees = Employee.query.all()
    return jsonify([employee.to_dict() for employee in employees])
    # json_products = list(map(lambda x: x.to_json(), products)) # same logic
    # return jsonify({"contacts": json_products}), 200


@app.route("/employees/<int:employee_id>", methods=["GET"])
def get_employee(employee_id):
    employee = Employee.query.get(employee_id)
    if employee:
        return jsonify(employee.to_dict())
    else:
        return jsonify({"error": "Employee not found"}), 404


@app.route("/employees", methods=["POST"])
def create_employee():
    data = request.get_json()

    new_employee = Employee(
        first_name=data["first_name"],
        last_name=data["last_name"],
        email=data["email"],
        telephone=data["telephone"],
        hire_date = data["hire_date"],
        hourly_pay=data["hourly_pay"],
        job=data["job"],
    )

    db.session.add(new_employee)
    db.session.commit()

    return jsonify(new_employee.to_dict()), 201


@app.route("/employees/<int:employee_id>", methods=["PUT"])
def update_employee(employee_id):
    data = request.get_json()

    employee = Employee.query.get(employee_id)
    if employee:
        employee.first_name = data.get("first_name", employee.first_name)
        employee.last_name = data.get("last_name", employee.last_name)
        employee.email = data.get("email", employee.email)
        employee.telephone = data.get("telephone", employee.telephone)
        employee.hire_date = data.get("hire_date", employee.hire_date),
        employee.hourly_pay = data.get("hourly_pay", employee.hourly_pay)
        employee.job = data.get("job", employee.job)

        db.session.commit()

        return jsonify(employee.to_dict())
    else:
        return jsonify({"error": "Employee not found"}), 404


@app.route("/employees/<int:employee_id>", methods=["DELETE"])
def delete_employee(employee_id):
    employee = Employee.query.get(employee_id)
    if employee:
        db.session.delete(employee)
        db.session.commit()

        return jsonify({"message": "Employee was deleted."})
    else:
        return jsonify({"error": "Employee not found"}), 404


# customers
@app.route("/customers", methods=["GET"])
def get_customers():
    customers = Customer.query.all()
    return jsonify([customer.to_dict() for customer in customers])
    # json_products = list(map(lambda x: x.to_json(), products)) # same logic
    # return jsonify({"contacts": json_products}), 200


@app.route("/customers/<int:customer_id>", methods=["GET"])
def get_customer(customer_id):
    customer = Customer.query.get(customer_id)
    if customer:
        return jsonify(customer.to_dict())
    else:
        return jsonify({"error": "Customer not found"}), 404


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


@app.route("/customers/<int:customer_id>", methods=["PUT"])
def update_customer(customer_id):
    data = request.get_json()

    customer = Customer.query.get(customer_id)
    if customer:
        customer.first_name = data.get("first_name", customer.first_name)
        customer.last_name = data.get("last_name", customer.last_name)
        customer.referral_id = data.get("referral_id", customer.referral_id)
        customer.email = data.get("email", customer.email)

        db.session.commit()

        return jsonify(customer.to_dict())
    else:
        return jsonify({"error": "Customer not found"}), 404


@app.route("/customers/<int:customer_id>", methods=["DELETE"])
def delete_customer(customer_id):
    customer = Customer.query.get(customer_id)
    if customer:
        db.session.delete(customer)
        db.session.commit()

        return jsonify({"message": "Customer was deleted."})
    else:
        return jsonify({"error": "Customer not found"}), 404


for rule in app.url_map.iter_rules():
    print(f"{rule.endpoint}: {rule.rule} {rule.methods}")


if __name__ == "__main__":
    app.run(debug=True)
