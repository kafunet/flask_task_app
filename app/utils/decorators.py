from functools import wraps

from flask import current_app, jsonify, request
from werkzeug.security import check_password_hash

from app.models import User


def api_key_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        # 1. Pobieramy klucz z nagłówka
        api_key = request.headers.get("X-API-Key")

        if not api_key:
            return jsonify({"error": "Brak klucza API w nagłówku X-API-Key."}), 401

        # 2. Szukamy użytkownika w bazie (ponieważ mamy hash, musimy sprawdzić wszystkich)
        # Uwaga: To uproszczenie. W produkcji dodaje się prefix do klucza (np. user_1_abc...),
        # aby szybko znaleźć użytkownika bez pętli.
        users = User.query.filter(User.api_key_hash.isnot(None)).all()

        valid_user = None
        for user in users:
            if check_password_hash(user.api_key_hash, api_key):
                valid_user = user
                break

        # 3. Weryfikacja
        if not valid_user:
            return jsonify({"error": "Nieprawidłowy klucz API."}), 403

        # 4. Przekazujemy użytkownika do widoku (jako current_api_user)
        return f(*args, current_api_user=valid_user, **kwargs)

    return decorated_function
