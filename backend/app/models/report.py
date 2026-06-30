from database.db import db


class Report(db.Model):
    __tablename__ = "reports"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    paste_id = db.Column(db.Integer, db.ForeignKey("pastes.id"), nullable=False)
    reason = db.Column(db.Text, nullable=False)
    status = db.Column(db.String(30), nullable=False, default="open")

    user = db.relationship("User", backref=db.backref("reports", lazy=True, cascade="all, delete-orphan"))
    paste = db.relationship("Paste", backref=db.backref("reports", lazy=True, cascade="all, delete-orphan"))

    def __init__(self, user_id, paste_id, reason, status="open"):
        self.user_id = user_id
        self.paste_id = paste_id
        self.reason = reason
        self.status = status

    def to_dict(self):
        return {
            "id": self.id,
            "user_id": self.user_id,
            "paste_id": self.paste_id,
            "reason": self.reason,
            "status": self.status
        }
