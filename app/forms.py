from flask import Flask
from flask_wtf import FlaskForm
from wtforms import (
    BooleanField,
    DateField,
    PasswordField,
    StringField,
    SubmitField,
    TextAreaField,
)
from wtforms.validators import (
    DataRequired,
    Email,
    EqualTo,
    InputRequired,
    Length,
    Optional,
)


class NoteForm(FlaskForm):
    title = StringField(
        "Podaj tytuł taska",
        validators=[
            DataRequired(message="Tytuł jest wymagany."),
            Length(max=120, message="Tytuł może mieć maksymalnie 120 znaków."),
        ],
    )
    content = TextAreaField(
        "Zapodaj tekst  do taksa żeby było jasne co i jak",
        validators=[DataRequired(message="Treść jest wymagana.")],
    )
    due_date = DateField(
        "Kiedy zakończysz taska ",
        validators=[
            InputRequired(message="Podanie daty jest wymagane")
        ],  # pole opcjonalne
        format="%Y-%m-%d",
    )
    done = BooleanField("Zrobione")
    is_private = BooleanField("Zadanie prywatne (widoczne tylko dla Ciebie) ")
    submit = SubmitField("Zapisz")


class CommentForm(FlaskForm):
    content = TextAreaField(
        "Napisz komentarz...",
        validators=[DataRequired(message="Tresc komentarza jest wymagana")],
    )
    is_private = BooleanField(
        "Komentarz prywatny (widoczny tylko dla Ciebie i autora zadania)"
    )
    submit = SubmitField("Dodaj komentarz ")


class SearchForm(FlaskForm):
    query = StringField("Szukaj", validators=[Optional(), Length(max=100)])
    only_open = BooleanField("Tylko nie zrobione")
    submit = SubmitField("Szukaj")


class EditNoteForm(NoteForm):
    submit = SubmitField("Zapisz zmiany")


class DateFilterForm(FlaskForm):
    date_from = DateField("Od", validators=[Optional()], format="%Y-%m-%d")
    date_to = DateField("Do", validators=[Optional()], format="%Y-%m-%d")
    submit = SubmitField("Filtruj")


class LoginForm(FlaskForm):
    email = StringField("E-mail", validators=[DataRequired(), Email()])
    password = PasswordField("Hasło", validators=[DataRequired()])
    remember = BooleanField("Zapamiętaj mnie")
    submit = SubmitField("Zaloguj")


class RegisterForm(FlaskForm):
    username = StringField(
        "Nazwa użytkownika",
        validators=[DataRequired(), Length(min=3, max=80)],
    )
    email = StringField("E-mail", validators=[DataRequired(), Email()])
    password = PasswordField("Hasło", validators=[DataRequired(), Length(min=8)])
    password_confirm = PasswordField(
        "Powtórz hasło",
        validators=[
            DataRequired(),
            EqualTo("password", message="Hasła muszą być identyczne."),
        ],
    )
    submit = SubmitField("Zarejestruj się")


class DateFilterForm(FlaskForm):
    date_from = DateField("Od", validators=[Optional()], format="%Y-%m-%d")
    date_to = DateField("Do", validators=[Optional()], format="%Y-%m-%d")
    submit = SubmitField("Filtruj")
