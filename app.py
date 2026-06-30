from flask import Flask
from config import Config
from flask import render_template
from flask_jwt_extended import JWTManager

from models import db
from flask import render_template
# Models
from models.user import User
from models.employee import Employee
from models.leave_balance import LeaveBalance
from models.leave_request import LeaveRequest
from models.audit import AuditLog
from models.notification import Notification

# Blueprints
from routes.auth_routes import auth_bp
from routes.employee_routes import employee_bp
from routes.leave_routes import leave_bp
from routes.report_routes import report_bp


app = Flask(__name__)
app.config.from_object(Config)

db.init_app(app)

jwt = JWTManager(app)

app.register_blueprint(auth_bp)
app.register_blueprint(employee_bp)
app.register_blueprint(leave_bp)
app.register_blueprint(report_bp)

@app.route("/")
def home():
    return {
        "message": "Leave Management System API",
        "status": "Running"
    }


@app.route("/health")
def health():
    return {
        "status": "UP",
        "database": "Connected"
    }


with app.app_context():
    db.create_all()

@app.route("/login-page")
def login_page():
    return render_template("login.html")


@app.route("/dashboard-page")
def dashboard_page():
    return render_template("dashboard.html")


@app.route("/employees-page")
def employees_page():
    return render_template("employees.html")


@app.route("/leave-page")
def leave_page():
    return render_template("leave.html")


@app.route("/reports-page")
def reports_page():
    return render_template("reports.html")

if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True
    )