from flask import Blueprint, render_template, request, flash, redirect, url_for
from flask_mail import Message as MailMessage
from models import db
from models.message import Message

contact_bp = Blueprint("contact", __name__)


@contact_bp.route("/contact", methods=["GET", "POST"])
def contact(mail=None):
    if request.method == "POST":
        name    = request.form.get("name",    "").strip()
        email   = request.form.get("email",   "").strip()
        subject = request.form.get("subject", "").strip()
        body    = request.form.get("body",    "").strip()

        # ── Validation basique ─────────────────────────
        errors = []
        if not name:    errors.append("Le nom est requis.")
        if not email:   errors.append("L'email est requis.")
        if not subject: errors.append("Le sujet est requis.")
        if not body:    errors.append("Le message est requis.")

        if errors:
            for e in errors:
                flash(e, "error")
            return render_template("contact.html",
                                   form_data=request.form)

        # ── Sauvegarde en base ─────────────────────────
        msg = Message(
            name=name, email=email,
            subject=subject, body=body
        )
        db.session.add(msg)
        db.session.commit()

        # ── Envoi email (optionnel) ────────────────────
        try:
            from app import mail as app_mail
            mail_msg = MailMessage(
                subject=f"[Portfolio] {subject}",
                recipients=["tamsarr750@gmail.com"],
                body=f"De : {name} <{email}>\n\n{body}"
            )
            app_mail.send(mail_msg)
        except Exception:
            pass  # Email non bloquant

        flash("Message envoyé avec succès ! Je vous répondrai bientôt.", "success")
        return redirect(url_for("contact.contact"))

    return render_template("contact.html", form_data={})