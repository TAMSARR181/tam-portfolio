import os
from flask import (Blueprint, render_template, request,
                   redirect, url_for, flash, current_app)
from flask_login import login_user, logout_user, login_required, current_user
from werkzeug.utils import secure_filename
from models import db
from models.user import User
from models.project import Project
from models.message import Message

admin_bp = Blueprint("admin", __name__, url_prefix="/admin")

THEMES = ["cryptographie", "reseaux", "audit"]
LEVELS = ["Master 1 – Semestre 1", "Master 1 – Semestre 2", "Master 2"]


def allowed_file(filename):
    return "." in filename and \
           filename.rsplit(".", 1)[1].lower() in current_app.config["ALLOWED_EXTENSIONS"]


# ── Login ──────────────────────────────────────────────────────────────────────
@admin_bp.route("/login", methods=["GET", "POST"])
def login():
    if current_user.is_authenticated:
        return redirect(url_for("admin.dashboard"))

    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")
        user = User.query.filter_by(username=username).first()

        if user and user.check_password(password):
            login_user(user)
            return redirect(url_for("admin.dashboard"))

        flash("Identifiants incorrects.", "error")

    return render_template("admin/login.html")


@admin_bp.route("/logout")
@login_required
def logout():
    logout_user()
    return redirect(url_for("main.index"))


# ── Dashboard ──────────────────────────────────────────────────────────────────
@admin_bp.route("/")
@login_required
def dashboard():
    total_projects  = Project.query.count()
    total_messages  = Message.query.count()
    unread_messages = Message.query.filter_by(is_read=False).count()
    recent_messages = Message.query.order_by(
                          Message.created_at.desc()).limit(5).all()
    return render_template("admin/dashboard.html",
                           total_projects=total_projects,
                           total_messages=total_messages,
                           unread_messages=unread_messages,
                           recent_messages=recent_messages)


# ── Projets ────────────────────────────────────────────────────────────────────
@admin_bp.route("/projects")
@login_required
def manage_projects():
    projects = Project.query.order_by(Project.created_at.desc()).all()
    return render_template("admin/projects.html", projects=projects)


@admin_bp.route("/projects/add", methods=["GET", "POST"])
@login_required
def add_project():
    if request.method == "POST":
        title       = request.form.get("title",       "").strip()
        description = request.form.get("description", "").strip()
        theme       = request.form.get("theme",       "").strip()
        level       = request.form.get("level",       "").strip()
        tools       = request.form.get("tools",       "").strip()
        pdf_file    = None

        # ── Upload PDF ─────────────────────────────────
        if "pdf" in request.files:
            file = request.files["pdf"]
            if file and file.filename and allowed_file(file.filename):
                filename = secure_filename(file.filename)
                save_path = os.path.join(
                    current_app.config["UPLOAD_FOLDER"], filename)
                file.save(save_path)
                pdf_file = filename

        project = Project(title=title, description=description,
                          theme=theme, level=level,
                          tools=tools, pdf_file=pdf_file)
        db.session.add(project)
        db.session.commit()
        flash("Projet ajouté avec succès !", "success")
        return redirect(url_for("admin.manage_projects"))

    return render_template("admin/add_project.html",
                           themes=THEMES, levels=LEVELS)


@admin_bp.route("/projects/delete/<int:project_id>", methods=["POST"])
@login_required
def delete_project(project_id):
    project = Project.query.get_or_404(project_id)
    db.session.delete(project)
    db.session.commit()
    flash("Projet supprimé.", "success")
    return redirect(url_for("admin.manage_projects"))


# ── Messages ───────────────────────────────────────────────────────────────────
@admin_bp.route("/messages")
@login_required
def messages():
    all_messages = Message.query.order_by(Message.created_at.desc()).all()
    return render_template("admin/messages.html", messages=all_messages)


@admin_bp.route("/messages/<int:msg_id>")
@login_required
def read_message(msg_id):
    msg = Message.query.get_or_404(msg_id)
    msg.is_read = True
    db.session.commit()
    return render_template("admin/read_message.html", message=msg)