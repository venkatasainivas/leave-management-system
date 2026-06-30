from models import db
from datetime import datetime

class AuditLog(db.Model):

    __tablename__ = "audit_logs"

    id = db.Column(
        db.Integer,
        primary_key=True
    )
    user_id = db.Column(
        db.Integer
    )
    action = db.Column(
        db.String(255)
    )
    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )