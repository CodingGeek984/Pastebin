from datetime import datetime

from database.db import db


class Comment(db.Model):
    __tablename__ = "comments"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    paste_id = db.Column(db.Integer, db.ForeignKey("pastes.id"), nullable=False)
    content = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    user = db.relationship("User", backref=db.backref("comments", lazy=True, cascade="all, delete-orphan"))
    paste = db.relationship("Paste", backref=db.backref("comments", lazy=True, cascade="all, delete-orphan"))

    def __init__(self, user_id, paste_id, content):
        self.user_id = user_id
        self.paste_id = paste_id
        self.content = content

    def to_dict(self):
        return {
            "id": self.id,
            "user_id": self.user_id,
            "username": self.user.username if self.user else None,
            "paste_id": self.paste_id,
            "content": self.content,
            "created_at": self.created_at.isoformat() if self.created_at else None
        }
