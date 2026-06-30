from flask import Blueprint
from flask import request
from flask import jsonify

from flask_jwt_extended import jwt_required

from models import db
from models.employee import Employee

from utils.role_required import role_required

employee_bp = Blueprint(
    "employee",
    __name__
)



@employee_bp.route(
    "/employees",
    methods=["POST"]
)
@jwt_required()
@role_required("HR")
def add_employee():

    data = request.get_json()

    employee = Employee(
        employee_code=data["employee_code"],
        name=data["name"],
        department=data["department"],
        designation=data["designation"],
        manager_id=data["manager_id"],
        email=data["email"]
    )

    db.session.add(employee)
    db.session.commit()

    return jsonify({
        "message": "Employee Added"
    }), 201


@employee_bp.route(
    "/employees",
    methods=["GET"]
)
@jwt_required()
def get_employees():

    employees = Employee.query.all()

    result = []

    for emp in employees:

        result.append({
            "id": emp.id,
            "employee_code": emp.employee_code,
            "name": emp.name,
            "department": emp.department,
            "designation": emp.designation,
            "manager_id": emp.manager_id,
            "email": emp.email
        })

    return jsonify(result)


@employee_bp.route(
    "/employees/<int:id>",
    methods=["GET"]
)
@jwt_required()
def get_employee(id):

    employee = Employee.query.get(id)

    if not employee:
        return jsonify({
            "message": "Employee Not Found"
        }), 404

    return jsonify({
        "id": employee.id,
        "employee_code": employee.employee_code,
        "name": employee.name,
        "department": employee.department,
        "designation": employee.designation,
        "manager_id": employee.manager_id,
        "email": employee.email
    })


@employee_bp.route(
    "/employees/<int:id>",
    methods=["PUT"]
)
@jwt_required()
@role_required("HR")
def update_employee(id):

    employee = Employee.query.get(id)

    if not employee:
        return jsonify({
            "message": "Employee Not Found"
        }), 404

    data = request.get_json()

    employee.name = data["name"]
    employee.department = data["department"]
    employee.designation = data["designation"]
    employee.manager_id = data["manager_id"]
    employee.email = data["email"]

    db.session.commit()

    return jsonify({
        "message": "Employee Updated"
    })


@employee_bp.route(
    "/employees/<int:id>",
    methods=["DELETE"]
)
@jwt_required()
@role_required("HR")
def delete_employee(id):

    employee = Employee.query.get(id)

    if not employee:
        return jsonify({
            "message": "Employee Not Found"
        }), 404

    db.session.delete(employee)
    db.session.commit()

    return jsonify({
        "message": "Employee Deleted"
    })