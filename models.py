from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import uuid

db = SQLAlchemy()

class Incident(db.Model):
    __tablename__ = 'incidents'

    sys_id = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    number = db.Column(db.String(20), unique=True, nullable=False)
    short_description = db.Column(db.Text, nullable=False)
    priority = db.Column(db.String(10), nullable=False)
    status = db.Column(db.String(20), default='New')
    escalation_level = db.Column(db.Integer, default=0)
    escalation_time = db.Column(db.DateTime, nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {
            'sys_id': self.sys_id,
            'number': self.number,
            'short_description': self.short_description,
            'priority': self.priority,
            'status': self.status,
            'escalation_level': self.escalation_level,
            'escalation_time': self.escalation_time.isoformat() if self.escalation_time else None,
            'created_at': self.created_at.isoformat()
        }
