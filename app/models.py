import uuid
from datetime import datetime, timezone
from .db import db


class ProvisionLog(db.Model):
    __tablename__ = "provision_logs"

    id = db.Column(db.Integer, primary_key=True)
    request_id = db.Column(db.String(36), unique=True, nullable=False)
    username = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), nullable=False)
    wordpress_version = db.Column(db.String(20), nullable=False)
    created_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))

    def __init__(self, username, email, wordpress_version):
        self.request_id = str(uuid.uuid4())
        self.username = username
        self.email = email
        self.wordpress_version = wordpress_version