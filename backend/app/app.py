import os

from dotenv import load_dotenv

from flask import Flask
from flask_jwt_extended import JWTManager
from flask_cors import CORS

from config.db import db

# =====================
# ROUTES
# =====================

from routes.auth_routes import auth_bp
from routes.user_routes import user_bp
from routes.paste_routes import paste_bp
from routes.comment_routes import comment_bp
from routes.like_routes import like_bp
from routes.tag_routes import tag_bp
from routes.search_routes import search_bp
from routes.report_routes import report_bp
from routes.stats_routes import stats_bp
from routes.api_token_routes import token_bp
from routes.admin_routes import admin_bp

# =====================
# ENV
# =====================

load_dotenv()

app = Flask(__name__)
app.url_map.strict_slashes = False

# =====================
# DATABASE
# =====================

DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")
DB_NAME = os.getenv("DB_NAME")
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")

if all([DB_HOST, DB_PORT, DB_NAME, DB_USER, DB_PASSWORD]):
    app.config["SQLALCHEMY_DATABASE_URI"] = (
        f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}"
        f"@{DB_HOST}:{DB_PORT}/{DB_NAME}"
    )
else:
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///pastebin.db"

app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

# =====================
# JWT
# =====================

app.config["JWT_SECRET_KEY"] = os.getenv(
    "JWT_SECRET_KEY",
    "dev-secret-change-me-dev-secret-change-me"
)

# =====================
# INIT EXTENSIONS
# =====================

db.init_app(app)

jwt = JWTManager(app)

CORS(app)

# =====================
# REGISTER BLUEPRINTS
# =====================

app.register_blueprint(
    auth_bp,
    url_prefix="/api/auth"
)

app.register_blueprint(
    user_bp,
    url_prefix="/api/users"
)

app.register_blueprint(
    paste_bp,
    url_prefix="/api/pastes"
)

app.register_blueprint(
    comment_bp,
    url_prefix="/api/comments"
)

app.register_blueprint(
    like_bp,
    url_prefix="/api/likes"
)

app.register_blueprint(
    tag_bp,
    url_prefix="/api/tags"
)

app.register_blueprint(
    search_bp,
    url_prefix="/api/search"
)

app.register_blueprint(
    report_bp,
    url_prefix="/api/reports"
)

app.register_blueprint(
    stats_bp,
    url_prefix="/api/stats"
)

app.register_blueprint(
    token_bp,
    url_prefix="/api/tokens"
)

app.register_blueprint(
    admin_bp,
    url_prefix="/api/admin"
)

# =====================
# ROOT
# =====================

@app.route("/")
def home():

    return {
        "success": True,
        "project": "Pastebin API",
        "version": "1.0"
    }

# =====================
# CREATE TABLES
# =====================

with app.app_context():
    db.create_all()

# =====================
# RUN
# =====================

if __name__ == "__main__":
    app.run(
        debug=True,
        host="0.0.0.0",
        port=5000
    )
