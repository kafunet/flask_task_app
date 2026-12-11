from flask_bcrypt import Bcrypt
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address
from flask_login import LoginManager
from flask_migrate import Migrate
from flask_sqlalchemy import SQLAlchemy
from flask_wtf.csrf import CSRFProtect


def limit_key_func():
    # 1. Szukamy klucza API w nagłówkach (obsługujemy dwa popularne standardy)
    api_key = request.headers.get("X-API-Key") or request.headers.get("Authorization")

    # 2. Jeśli klucz istnieje, limit jest przypisany do tego klucza
    if api_key:
        return f"api_key:{api_key}"

    # 3. Jeśli nie ma klucza (np. zwykły użytkownik w przeglądarce), limit pada na IP
    return get_remote_address


db = SQLAlchemy()
bcrypt = Bcrypt()
login_manager = LoginManager()
migrate = Migrate()
csrf = CSRFProtect()


limiter = Limiter(key_func=get_remote_address)
