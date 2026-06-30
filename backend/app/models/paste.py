from datetime import datetime, timedelta

from database.db import db


class Paste(db.Model):
    __tablename__ = "pastes"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    title = db.Column(db.String(160), nullable=False)
    content = db.Column(db.Text, nullable=False)
    syntax = db.Column(db.String(60), nullable=False, default="plain")
    visibility = db.Column(db.String(20), nullable=False, default="public")
    password = db.Column(db.String(255), nullable=True)
    views = db.Column(db.Integer, nullable=False, default=0)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    expires_at = db.Column(db.DateTime, nullable=True)

    user = db.relationship("User", backref=db.backref("pastes", lazy=True, cascade="all, delete-orphan"))

    def __init__(self, user_id, title, content, syntax="plain", visibility="public", password=None, views=0, expires_at=None):
        self.user_id = user_id
        self.title = title
        self.content = content
        self.syntax = syntax or "plain"
        self.visibility = visibility or "public"
        self.password = password or None
        self.views = views or 0
        self.expires_at = expires_at

    def to_dict(self):
        return {
            "id": self.id,
            "user_id": self.user_id,
            "username": self.user.username if self.user else None,
            "title": self.title,
            "content": self.content,
            "syntax": self.syntax,
            "visibility": self.visibility,
            "is_protected": bool(self.password),
            "views": self.views,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "expires_at": self.expires_at.isoformat() if self.expires_at else None
        }
