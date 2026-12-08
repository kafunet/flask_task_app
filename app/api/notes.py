from flask import Blueprint, jsonify, request
from flask_login import current_user, login_required

from ..extensions import db
from ..models import Note

api_notes_bp = Blueprint("api_notes", __name__)


@api_notes_bp.route("/notes", methods=["GET"])
@login_required
def get_notes():
    notes = Note.query.filter_by(user_id=current_user.id).all()
    return jsonify(
        [
            {"id": n.id, "title": n.title, "content": n.content, "done": n.done}
            for n in notes
        ]
    )


@api_notes_bp.route("/notes", methods=["POST"])
@login_required
def create_note():
    data = request.get_json()
    # ... prosta walidacja ...
    note = Note(title=data["title"], content=data["content"], user_id=current_user.id)
    db.session.add(note)
    db.session.commit()
    return jsonify({"id": note.id, "message": "Utworzono"}), 201
