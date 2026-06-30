from models import db

class LeaveRequest(db.Model):

    __tablename__ = "leave_requests"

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

    from_date = db.Column(
        db.Date
    )

    to_date = db.Column(
        db.Date
    )

    total_days = db.Column(
        db.Integer
    )

    reason = db.Column(
        db.Text
    )

    status = db.Column(
        db.String(20),
        default="Pending"
    )