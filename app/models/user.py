from flask_login import UserMixin

from ..extensions import bcrypt, db


class User(db.Model, UserMixin):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=True)
    email = db.Column(db.String(120), unique=True, nullable=True)
    password_hash = db.Column(db.String(128), nullable=False)
    api_key_hash = db.Column(db.String(128), nullable=True)

    notes = db.relationship("Note", backref="author", lazy=True)

    def set_password(self, pw):
        self.password_hash = bcrypt.generate_password_hash(pw).decode("utf-8")

    def check_password(self, pw):
        # POPRAWIONE: było self.check_password.hash (literówka)
        return bcrypt.check_password_hash(self.password_hash, pw)
