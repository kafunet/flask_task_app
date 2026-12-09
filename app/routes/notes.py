from datetime import date, datetime

from flask import Blueprint, abort, flash, redirect, render_template, url_for
from flask_login import current_user, login_required
from sqlalchemy.exc import SQLAlchemyError

from ..extensions import db
from ..forms import CommentForm, EditNoteForm, NoteForm
from ..models import Comment, Note

notes_bp = Blueprint("notes", __name__)
from sqlalchemy import or_


@notes_bp.route("/", methods=["GET", "POST"])  # <-- Dodajemy POST!
@login_required
def index():
    # Używamy NoteForm do tworzenia notatki
    form = NoteForm()

    # Jeśli formularz został wysłany i jest poprawny:
    if form.validate_on_submit():
        note = Note(
            title=form.title.data.strip(),
            content=form.content.data.strip(),
            due_date=form.due_date.data,
            done=form.done.data,
            is_private=form.is_private.data,  # <-- Zapisujemy prywatność!
            user_id=current_user.id,
        )
        db.session.add(note)
        db.session.commit()
        flash("Notatka została dodana.", "success")
        return redirect(url_for("notes.index"))

    # Pobieranie notatek (moje + publiczne) - bez filtrowania po datach
    query = Note.query.filter(
        or_(Note.user_id == current_user.id, Note.is_private == False)
    )

    notes = query.order_by(Note.due_date.asc().nullslast()).all()
    today = date.today()

    # Przekazujemy NoteForm do szablonu
    return render_template("index.html", notes=notes, form=form, today=today)


def parse_date(value):
    """Zamienia 'YYYY-MM-DD' na datetime.date lub None."""
    if not value:
        return None
    try:
        return date.fromisoformat(value)
    except ValueError:
        return None


@notes_bp.route("/add", methods=["GET", "POST"])
@login_required
def add_note():
    form = NoteForm()
    if form.validate_on_submit():
        note = Note(
            title=form.title.data.strip(),
            content=form.content.data.strip(),
            done=form.done.data,
            due_date=form.due_date.data,
            user_id=current_user.id,  # <-- przypisz właściciela
        )
        try:
            db.session.add(note)
            db.session.commit()
            flash("Notatka została dodana.", "success")
            return redirect(url_for("notes.index"))
        except SQLAlchemyError:
            db.session.rollback()
            flash("Wystąpił błąd podczas zapisu notatki. Spróbuj ponownie.", "error")
    if form.errors:
        print("BŁĘDY FORMULARZA:", form.errors)
    from flask import request

    print("DANE Z FORMULARZA HTML:", request.form)
    return render_template("add.html", form=form)


@notes_bp.route("/<int:note_id>/comments", methods=["GET", "POST"])
@login_required
def add_comment(note_id):
    note = db.get_or_404(Note, note_id)
    if note.user_id != current_user.id and note.is_private:
        abort(403)
    form = CommentForm()
    if form.validate_on_submit():
        new_comment = Comment(
            content=form.content.data.strip(),
            author=current_user,
            note=note,
            is_private=form.is_private.data,
        )
        try:
            db.session.add(new_comment)
            db.session.commit()
            flash("Komentarz zostal dodany")
            return redirect(url_for("notes.add_comment", note_id=note.id))
        except SQLAlchemyError:
            db.session.rollback()
            flash("Wystapil blad podczas zapisu komnetarza. Sprobuj ponownie.", "error")

    return render_template("comments.html", note=note, form=form)


@notes_bp.route("/toggle/<int:note_id>", methods=["POST"])
@login_required
def toggle_note(note_id):
    note = db.get_or_404(Note, note_id)
    if note.user_id != current_user.id:
        abort(403)  # zalogowany, ale to nie jego notatka
    note.done = not note.done
    db.session.commit()
    return redirect(url_for("notes.index"))


@notes_bp.route("/edit/<int:note_id>", methods=["GET", "POST"])
@login_required
def edit_note(note_id):
    note = db.get_or_404(Note, note_id)
    if note.user_id != current_user.id:
        abort(403)

    form = EditNoteForm(obj=note)
    if form.validate_on_submit():
        note.title = form.title.data.strip()
        note.content = form.content.data.strip()
        note.due_date = form.due_date.data
        note.done = form.done.data
        note.is_private = form.is_private.data
        db.session.commit()
        flash("Notatka została zaktualizowana.", "success")
        return redirect(url_for("notes.index"))

    return render_template("edit.html", form=form, note=note)


@notes_bp.route("/delete/<int:note_id>", methods=["POST"])
@login_required
def delete_note(note_id):
    note = db.get_or_404(Note, note_id)
    if note.user_id != current_user.id:
        abort(403)
    db.session.delete(note)
    db.session.commit()
    return redirect(url_for("notes.index"))


@notes_bp.route("/archive")
@login_required
def archive():
    notes = (
        Note.query.filter_by(user_id=current_user.id, archived=True)
        .order_by(Note.archived_at.desc())
        .all()
    )
    return render_template("archive.html", notes=notes)


@notes_bp.route("/archive/<int:note_id>", methods=["POST"])
@login_required
def archive_task(note_id):
    note = db.get_or_404(Note, note_id)
    if note.user_id != current_user.id:
        abort(403)
    if not note.archived:
        note.archived = True
        note.archived_at = (
            datetime.utcnow()
        )  # POPRAWIONE: było datetime.datetime.utcnow()
        db.session.commit()
    return redirect(url_for("notes.index"))


@notes_bp.route("/unarchive/<int:note_id>", methods=["POST"])
@login_required
def unarchive_task(note_id):
    note = db.get_or_404(Note, note_id)
    if note.user_id != current_user.id:
        abort(403)
    if note.archived:
        note.archived = False
        note.archived_at = None
        db.session.commit()
    return redirect(url_for("notes.archive"))
