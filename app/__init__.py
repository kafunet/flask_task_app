from flask import Flask, jsonify, redirect, request, url_for

from .config import config_by_name
from .extensions import bcrypt, csrf, db, limiter, login_manager, migrate


def create_app(config_name="development"):
    app = Flask(__name__)
    app.config.from_object(config_by_name[config_name])

    db.init_app(app)
    bcrypt.init_app(app)
    login_manager.init_app(app)
    migrate.init_app(app, db)
    csrf.init_app(app)
    limiter.init_app(app)

    login_manager.login_view = "auth.login"
    login_manager.login_message = "Zaloguj sie, aby kontynuowac"

    # Imported models
    from . import models

    # Register Blueprint for init_app
    from .routes.auth import auth_bp
    from .routes.notes import notes_bp

    app.register_blueprint(auth_bp, url_prefix="/auth")
    app.register_blueprint(notes_bp, url_prefix="/notes")

    from .api.notes import api_notes_bp

    app.register_blueprint(api_notes_bp, url_prefix="/api")

    @login_manager.unauthorized_handler
    def unauthorized():
        # Jeśli to zapytanie do API, zwróć JSON i kod 401
        if request.path.startswith("/api/"):
            return jsonify({"error": "Brak autoryzacji. Zaloguj się."}), 401

        # Dla zwykłych stron HTML zachowaj domyślne przekierowanie
        return redirect(url_for("auth.login", next=request.url))

    return app
