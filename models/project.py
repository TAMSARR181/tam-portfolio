from datetime import datetime
from models import db

class Project(db.Model):
    __tablename__ = "projects"

    id          = db.Column(db.Integer, primary_key=True)
    title       = db.Column(db.String(150), nullable=False)
    description = db.Column(db.Text, nullable=False)
    
    # Thématique : "cryptographie" | "reseaux" | "audit"
    theme       = db.Column(db.String(50), nullable=False)
    
    # Niveau : "Master 1 – Semestre 1" | "Master 1 – Semestre 2" | "Master 2"
    level       = db.Column(db.String(50), nullable=False)
    
    # Technologies / outils utilisés (ex: "Wireshark, Python, Nessus")
    tools       = db.Column(db.String(255), nullable=True)
    
    # Nom du fichier PDF stocké dans static/pdfs/
    pdf_file    = db.Column(db.String(255), nullable=True)
    
    # Date d'ajout
    created_at  = db.Column(db.DateTime, default=datetime.utcnow)

    # ── Propriétés utiles ──────────────────────────────────
    @property
    def theme_label(self):
        labels = {
            "cryptographie": "🔐 Cryptographie",
            "reseaux":       "🌐 Réseaux & Sécurité",
            "audit":         "📋 Audit & Conformité",
        }
        return labels.get(self.theme, self.theme)

    @property
    def theme_color(self):
        colors = {
            "cryptographie": "purple",
            "reseaux":       "blue",
            "audit":         "cyan",
        }
        return colors.get(self.theme, "blue")

    @property
    def has_pdf(self):
        return self.pdf_file is not None and self.pdf_file != ""

    def __repr__(self):
        return f"<Project {self.title}>"