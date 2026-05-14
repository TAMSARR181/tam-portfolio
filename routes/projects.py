from flask import Blueprint, render_template, abort
from models.project import Project

projects_bp = Blueprint("projects", __name__)

THEMES = {
    "cryptographie": {"label": "Cryptographie",       "icon": "🔐", "color": "purple"},
    "reseaux":       {"label": "Réseaux & Sécurité",  "icon": "🌐", "color": "blue"},
    "audit":         {"label": "Audit & Conformité",  "icon": "📋", "color": "cyan"},
}


@projects_bp.route("/projects")
def list_projects():
    projects_by_theme = {}
    for theme_key, theme_info in THEMES.items():
        projects = Project.query.filter_by(theme=theme_key)\
                                .order_by(Project.created_at.desc()).all()
        projects_by_theme[theme_key] = {
            "info":     theme_info,
            "projects": projects,
        }
    return render_template(
        "projects/list.html",
        projects_by_theme=projects_by_theme
    )


@projects_bp.route("/projects/<int:project_id>")
def project_detail(project_id):
    project = Project.query.get_or_404(project_id)
    return render_template("projects/detail.html", project=project)