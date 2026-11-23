from datetime import datetime, timezone

from configs.config import db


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
