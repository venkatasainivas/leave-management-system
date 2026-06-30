from models import db

class LeaveBalance(db.Model):

    __tablename__ = "leave_balances"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    employee_id = db.Column(
        db.Integer
    )

    leave_type = db.Column(
        db.String(50)
    )

    balance = db.Column(
        db.Integer
    )