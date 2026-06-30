from database.db import db


class Like(db.Model):
    __tablename__ = "likes"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    paste_id = db.Column(db.Integer, db.ForeignKey("pastes.id"), nullable=False)

    __table_args__ = (db.UniqueConstraint("user_id", "paste_id", name="unique_user_paste_like"),)

    user = db.relationship("User", backref=db.backref("likes", lazy=True, cascade="all, delete-orphan"))
    paste = db.relationship("Paste", backref=db.backref("likes", lazy=True, cascade="all, delete-orphan"))

    def __init__(self, user_id, paste_id):
        self.user_id = user_id
        self.paste_id = paste_id

    def to_dict(self):
        return {
            "id": self.id,
            "user_id": self.user_id,
            "paste_id": self.paste_id
        }
