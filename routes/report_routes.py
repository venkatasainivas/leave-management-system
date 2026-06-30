from flask import Blueprint
from flask import jsonify

from flask_jwt_extended import jwt_required

from models.employee import Employee
from models.leave_request import LeaveRequest
from models.leave_balance import LeaveBalance

report_bp = Blueprint(
    "report",
    __name__
)



@report_bp.route(
    "/dashboard",
    methods=["GET"]
)
@jwt_required()
def dashboard():

    total_employees = Employee.query.count()

    total_leaves = LeaveRequest.query.count()

    approved = LeaveRequest.query.filter_by(
        status="Approved"
    ).count()

    rejected = LeaveRequest.query.filter_by(
        status="Rejected"
    ).count()

    pending = LeaveRequest.query.filter_by(
        status="Pending"
    ).count()

    return jsonify({
        "total_employees": total_employees,
        "total_leaves": total_leaves,
        "approved_leaves": approved,
        "rejected_leaves": rejected,
        "pending_leaves": pending
    })



@report_bp.route(
    "/reports/employees",
    methods=["GET"]
)
@jwt_required()
def employee_report():

    employees = Employee.query.all()

    result = []

    for emp in employees:

        result.append({
            "id": emp.id,
            "employee_code": emp.employee_code,
            "name": emp.name,
            "department": emp.department,
            "designation": emp.designation,
            "email": emp.email
        })

    return jsonify(result)


@report_bp.route(
    "/reports/leaves",
    methods=["GET"]
)
@jwt_required()
def leave_report():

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
            "status": leave.status
        })

    return jsonify(result)



@report_bp.route(
    "/reports/pending",
    methods=["GET"]
)
@jwt_required()
def pending_report():

    leaves = LeaveRequest.query.filter_by(
        status="Pending"
    ).all()

    result = []

    for leave in leaves:

        result.append({
            "id": leave.id,
            "employee_id": leave.employee_id,
            "leave_type": leave.leave_type,
            "status": leave.status
        })

    return jsonify(result)



@report_bp.route(
    "/reports/balances",
    methods=["GET"]
)
@jwt_required()
def leave_balance_report():

    balances = LeaveBalance.query.all()

    result = []

    for balance in balances:

        result.append({
            "employee_id": balance.employee_id,
            "leave_type": balance.leave_type,
            "balance": balance.balance
        })

    return jsonify(result)