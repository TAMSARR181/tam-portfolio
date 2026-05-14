from flask import Blueprint, render_template

main_bp = Blueprint("main", __name__)

SKILLS = {
    "Cryptographie & Mathématiques": {
        "icon": "🔐",
        "color": "purple",
        "skill_list": [
            "Cryptographie symétrique & asymétrique",
            "Cryptanalyse",
            "Codes correcteurs d'erreurs",
            "Théorie des nombres",
            "Algèbre & Théorie des groupes",
            "Algèbre linéaire",
            "Mathématiques discrètes",
            "Protocoles cryptographiques",
        ],
    },
    "Sécurité des Réseaux": {
        "icon": "🌐",
        "color": "blue",
        "skill_list": [
            "Sécurité des réseaux TCP/IP",
            "Analyse de trafic (Wireshark)",
            "VPN & IPSec",
            "Pare-feu NG (SOPHOS, Forti)",
            "IDS/IPS (Snort, Suricata)",
            "SIEM / SOC (Wazuh)",
            "PKI & Certificats SSL/TLS",
            "WAF & Proxy",
        ],
    },
    "Audit & Conformité": {
        "icon": "📋",
        "color": "cyan",
        "skill_list ": [
            "ISO 27001 / 27002",
            "EBIOS RM",
            "OWASP TOP 10",
            "PCI DSS",
            "RGPD / CDP",
            "NIST CSF",
            "CIS Controls",
            "DORA & NIS 2",
        ],
    },
    "Développement & Outils": {
        "icon": "💻",
        "color": "green",
        "items": [
            "Python",
            "Java & Java EE",
            "Flask",
            "SQL / SQLite",
            "Git & GitHub",
            "Linux / Bash",
            "Nessus (Scan de ports)",
            "Metasploit",
        ],
    },
}


@main_bp.route("/")
def index():
    return render_template("index.html")


@main_bp.route("/about")
def about():
    return render_template("about.html")


@main_bp.route("/skills")
def skills():
    return render_template("skills.html", skills=SKILLS)