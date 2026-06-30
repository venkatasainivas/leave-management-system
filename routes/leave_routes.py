from flask import Blueprint
from flask import request
from flask import jsonify

from datetime import datetime

from flask_jwt_extended import jwt_required

from models import db
from models.leave_request import LeaveRequest
from models.leave_balance import LeaveBalance
from models.audit import AuditLog
from models.notification import Notification

from utils.role_required import role_required

leave_bp = Blueprint(
    "leave",
    __name__
)



@leave_bp.route(
    "/leave/apply",
    methods=["POST"]
)
@jwt_required()
def apply_leave():

    data = request.get_json()

    employee_id = data["employee_id"]
    leave_type = data["leave_type"]

    from_date = datetime.strptime(
        data["from_date"],
        "%Y-%m-%d"
    ).date()

    to_date = datetime.strptime(
        data["to_date"],
        "%Y-%m-%d"
    ).date()

    if from_date > to_date:
        return jsonify({
            "message": "Invalid date range"
        }), 400

    total_days = (
        to_date - from_date
    ).days + 1

    balance = LeaveBalance.query.filter_by(
        employee_id=employee_id,
        leave_type=leave_type
    ).first()

    if not balance:
        return jsonify({
            "message": "Leave balance not found"
        }), 404

    if balance.balance < total_days:
        return jsonify({
            "message": "Insufficient leave balance"
        }), 400

    overlap = LeaveRequest.query.filter(
        LeaveRequest.employee_id == employee_id,
        LeaveRequest.status != "Rejected",
        LeaveRequest.from_date <= to_date,
        LeaveRequest.to_date >= from_date
    ).first()

    if overlap:
        return jsonify({
            "message": "Leave dates overlap"
        }), 400

    leave = LeaveRequest(
        employee_id=employee_id,
        leave_type=leave_type,
        from_date=from_date,
        to_date=to_date,
        total_days=total_days,
        reason=data["reason"],
        status="Pending"
    )

    db.session.add(leave)

    audit = AuditLog(
        user_id=employee_id,
        action="Leave Applied"
    )

    db.session.add(audit)

    notification = Notification(
        employee_id=employee_id,
        message="Leave Request Submitted"
    )

    db.session.add(notification)

    db.session.commit()

    return jsonify({
        "message": "Leave Applied Successfully"
    }), 201



@leave_bp.route(
    "/leave",
    methods=["GET"]
)
@jwt_required()
def get_leaves():

    leaves = LeaveRequest.query.all()

    result = []

    for leave in leaves:

        result.append({
            "id": leave.id,
            "employee_id": leave.employee_id,
            "leave_type": leave.leave_type,
            "from_date": str(leave.from_date),
            "to_date": str(leave.to_date),
            "total_days": leave.total_days,
            "reason": leave.reason,
            "status": leave.status
        })

    return jsonify(result)


@leave_bp.route(
    "/leave/<int:id>/approve",
    methods=["POST"]
)
@jwt_required()
@role_required("Manager")
def approve_leave(id):

    leave = LeaveRequest.query.get(id)

    if not leave:
        return jsonify({
            "message": "Leave Not Found"
        }), 404

    if leave.status == "Approved":
        return jsonify({
            "message": "Already Approved"
        }), 400

    balance = LeaveBalance.query.filter_by(
        employee_id=leave.employee_id,
        leave_type=leave.leave_type
    ).first()

    balance.balance -= leave.total_days

    leave.status = "Approved"

    audit = AuditLog(
        user_id=leave.employee_id,
        action=f"Leave {leave.id} Approved"
    )

    notification = Notification(
        employee_id=leave.employee_id,
        message="Your Leave Has Been Approved"
    )

    db.session.add(audit)
    db.session.add(notification)

    db.session.commit()

    return jsonify({
        "message": "Leave Approved Successfully"
    })




@leave_bp.route(
    "/leave/<int:id>/reject",
    methods=["POST"]
)
@jwt_required()
@role_required("Manager")
def reject_leave(id):

    leave = LeaveRequest.query.get(id)

    if not leave:
        return jsonify({
            "message": "Leave Not Found"
        }), 404

    leave.status = "Rejected"

    audit = AuditLog(
        user_id=leave.employee_id,
        action=f"Leave {leave.id} Rejected"
    )

    notification = Notification(
        employee_id=leave.employee_id,
        message="Your Leave Has Been Rejected"
    )

    db.session.add(audit)
    db.session.add(notification)

    db.session.commit()

    return jsonify({
        "message": "Leave Rejected Successfully"
    })