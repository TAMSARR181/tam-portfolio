import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    # ── Sécurité ──────────────────────────────────────────
    SECRET_KEY = os.getenv("SECRET_KEY", "dev_secret_key")
    WTF_CSRF_ENABLED    = True                    # ← AJOUTE
    WTF_CSRF_TIME_LIMIT = 3600

    # ── Base de données ───────────────────────────────────
    BASE_DIR    = os.path.abspath(os.path.dirname(__file__))
    SQLALCHEMY_DATABASE_URI = "sqlite:///" + os.path.join(BASE_DIR, "portfolio.db")
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # ── Email (Flask-Mail) ────────────────────────────────
    MAIL_SERVER   = "smtp.gmail.com"
    MAIL_PORT     = 587
    MAIL_USE_TLS  = True
    MAIL_USERNAME = os.getenv("MAIL_USERNAME")
    MAIL_PASSWORD = os.getenv("MAIL_PASSWORD")
    MAIL_DEFAULT_SENDER = os.getenv("MAIL_USERNAME")

    # ── Admin ─────────────────────────────────────────────
    ADMIN_USERNAME = os.getenv("ADMIN_USERNAME", "tamadmin")
    ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD", "admin123")

    # ── Upload fichiers ───────────────────────────────────
    UPLOAD_FOLDER  = os.path.join(BASE_DIR, "static", "pdfs")
    ALLOWED_EXTENSIONS = {"pdf"}
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16 MB max


class DevelopmentConfig(Config):
    DEBUG = True


class ProductionConfig(Config):
    DEBUG = False


config = {
    "development": DevelopmentConfig,
    "production":  ProductionConfig,
    "default":     DevelopmentConfig,
}