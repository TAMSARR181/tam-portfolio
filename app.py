import os
from flask import Flask
from flask_login import LoginManager
from flask_mail import Mail
from flask_wtf.csrf import CSRFProtect        # ← AJOUTE
from models import db
from models.user import User
from config import config

mail        = Mail()
login_manager = LoginManager()
csrf        = CSRFProtect()                   # ← AJOUTE


def create_app(config_name="default"):
    app = Flask(__name__)
    app.config.from_object(config[config_name])

    # ── Extensions ─────────────────────────
    db.init_app(app)
    mail.init_app(app)
    login_manager.init_app(app)
    csrf.init_app(app)                        # ← AJOUTE

    login_manager.login_view             = "admin.login"
    login_manager.login_message          = "Veuillez vous connecter."
    login_manager.login_message_category = "error"

    # ── Blueprints ──────────────────────────
    from routes.main     import main_bp
    from routes.projects import projects_bp
    from routes.contact  import contact_bp
    from routes.admin    import admin_bp

    app.register_blueprint(main_bp)
    app.register_blueprint(projects_bp)
    app.register_blueprint(contact_bp)
    app.register_blueprint(admin_bp)

    # ── DB & Admin ──────────────────────────
    with app.app_context():
        os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)
        db.create_all()
        _create_default_admin(app)

    return app


def _create_default_admin(app):
    admin = User.query.filter_by(
        username=app.config["ADMIN_USERNAME"]
    ).first()
    if not admin:
        admin = User(username=app.config["ADMIN_USERNAME"])
        admin.set_password(app.config["ADMIN_PASSWORD"])
        db.session.add(admin)
        db.session.commit()
        print(f"✅ Compte admin créé : {app.config['ADMIN_USERNAME']}")


@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))


if __name__ == "__main__":
    app = create_app("development")
    app.run(debug=True, host="0.0.0.0", port=5000)