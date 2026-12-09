from ..extensions import db, login_manager
from .user import User


class Note(db.Model):
    __tablename__ = "notes"

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(120), nullable=False)
    content = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, default=db.func.now(), nullable=True)
    done = db.Column(db.Boolean, nullable=False, default=False, server_default="0")
    due_date = db.Column(db.Date, nullable=True)
    archived = db.Column(db.Boolean, nullable=False, default=False, server_default="0")
    archived_at = db.Column(db.DateTime, nullable=True)
    is_private = db.Column(db.Boolean, default=False, nullable=False)

    # nullable=True, żeby nie wysypać migracji na istniejących notatkach
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=True)
    comments = db.relationship("Comment", backref="note", cascade="all, delete-orphan")

    def __repr__(self):
        return f"<Note {self.id}: {self.title}>"


@login_manager.user_loader
def load_user(user_id):
    return db.session.get(User, int(user_id))
