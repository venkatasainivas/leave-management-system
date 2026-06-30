from models import db

class Employee(db.Model):

    __tablename__ = "employees"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    employee_code = db.Column(
        db.String(50),
        unique=True
    )

    name = db.Column(
        db.String(100)
    )

    department = db.Column(
        db.String(100)
    )

    designation = db.Column(
        db.String(100)
    )
    manager_id = db.Column(
        db.Integer
    )
    email = db.Column(
        db.String(100)
    )