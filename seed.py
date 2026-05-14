"""
Seed : projets personnels de Hamza SARR
Lancer une seule fois : python seed.py
"""

from app import create_app
from models import db
from models.project import Project

app = create_app("development")

PROJECTS = [

    # ══════════════════════════════════════════════════════
    # 🌐 RÉSEAUX & SÉCURITÉ — Master 1 Semestre 1
    # ══════════════════════════════════════════════════════
    {
        "title": "Protocoles Applicatifs : HTTP/HTTPS, FTP, NTP, SNMP, SSH, RDP, SMTP, POP/IMAP",
        "description": (
            "Étude approfondie des protocoles applicatifs les plus utilisés dans "
            "les infrastructures réseau. Pour chaque protocole, analyse des "
            "fonctionnalités, du fonctionnement interne, des vulnérabilités connues "
            "et des solutions de sécurisation.\n\n"
            "HTTP/HTTPS : mécanismes de requêtes/réponses, certificats TLS, "
            "attaques (MITM, SSL Stripping) et bonnes pratiques HSTS.\n\n"
            "FTP/SFTP : transfert de fichiers, modes actif/passif, "
            "vulnérabilités (credentials en clair) et alternatives sécurisées.\n\n"
            "NTP : synchronisation d'horloge, attaques par amplification NTP, "
            "configuration sécurisée.\n\n"
            "SNMP : supervision réseau, différences entre SNMPv1/v2/v3, "
            "risques liés aux community strings et sécurisation.\n\n"
            "TELNET/SSH : accès distant, comparaison sécurité, configuration "
            "SSH (clés, bannières, fail2ban).\n\n"
            "RDP : bureau à distance Windows, attaques BlueKeep, "
            "NLA et bonnes pratiques de sécurisation.\n\n"
            "SMTP/POP/IMAP : protocoles de messagerie, attaques (spam, phishing, "
            "relay ouvert) et sécurisation (SPF, DKIM, DMARC)."
        ),
        "theme": "reseaux",
        "level": "Master 1 – Semestre 1",
        "tools": "Wireshark, Linux, OpenSSH, Postfix, Nmap",
    },

    # ══════════════════════════════════════════════════════
    # 🌐 RÉSEAUX & SÉCURITÉ — Master 1 Semestre 2
    # ══════════════════════════════════════════════════════
    {
        "title": "NAC & PacketFence : Contrôle d'Accès Réseau",
        "description": (
            "Déploiement et configuration de PacketFence, solution NAC "
            "(Network Access Control) open source pour le contrôle des accès "
            "réseau en environnement d'entreprise.\n\n"
            "Mise en place de l'authentification 802.1X avec FreeRADIUS pour "
            "vérifier l'identité des équipements avant tout accès au réseau. "
            "Configuration du portail captif pour les accès invités avec "
            "enregistrement et validation des équipements.\n\n"
            "Gestion du BYOD (Bring Your Own Device) : détection automatique "
            "des équipements non conformes, mise en quarantaine dans un VLAN "
            "isolé et procédure de remédiation avant autorisation d'accès.\n\n"
            "Intégration avec l'Active Directory pour la synchronisation des "
            "comptes utilisateurs et la gestion des politiques d'accès par rôle. "
            "Tests de conformité des postes (antivirus à jour, patches OS) "
            "avant autorisation de connexion au réseau de production."
        ),
        "theme": "reseaux",
        "level": "Master 1 – Semestre 2",
        "tools": "PacketFence, FreeRADIUS, 802.1X, Active Directory, Linux",
    },
    {
        "title": "Firewall FortiGate : Configuration et Sécurisation Avancée",
        "description": (
            "Configuration et administration avancée d'un pare-feu "
            "nouvelle génération FortiGate (NGFW) pour la protection "
            "d'une infrastructure réseau d'entreprise.\n\n"
            "Mise en place de l'architecture réseau : définition des zones "
            "(LAN, WAN, DMZ), configuration des interfaces et routage "
            "inter-zones avec politiques de sécurité granulaires.\n\n"
            "Configuration des règles ACL (Access Control Lists) pour le "
            "filtrage du trafic entrant et sortant selon les besoins métier. "
            "Mise en place du NAT (Source NAT et Destination NAT) pour "
            "la translation d'adresses et l'accès aux services internes.\n\n"
            "Activation des fonctionnalités NGFW : inspection SSL/TLS, "
            "filtrage applicatif (App Control), filtrage web par catégories, "
            "antivirus intégré et prévention des intrusions (IPS FortiGuard).\n\n"
            "Configuration d'un tunnel VPN IPSec Site-to-Site et "
            "d'un accès SSL-VPN pour les utilisateurs distants. "
            "Analyse des logs FortiGate et mise en place d'alertes "
            "pour la détection d'activités suspectes."
        ),
        "theme": "reseaux",
        "level": "Master 1 – Semestre 2",
        "tools": "FortiGate, FortiOS, IPSec, SSL-VPN, GNS3",
    },

    # ══════════════════════════════════════════════════════
    # 📋 AUDIT & CONFORMITÉ — Master 2
    # ══════════════════════════════════════════════════════
    {
        "title": "CIS Controls v8 : Mise en Œuvre des Contrôles de Sécurité Essentiels",
        "description": (
            "Étude et application des CIS Controls (Center for Internet Security) "
            "version 8 pour améliorer la posture de sécurité d'une organisation.\n\n"
            "Analyse des 18 contrôles prioritaires organisés en 3 groupes "
            "d'implémentation (IG1, IG2, IG3) selon la maturité de l'organisation :\n\n"
            "Contrôles fondamentaux (IG1) : inventaire des actifs matériels "
            "et logiciels, configuration sécurisée, gestion des comptes, "
            "protection des données et gestion des vulnérabilités.\n\n"
            "Contrôles structurels (IG2) : gestion des accès, audit des logs, "
            "protection des e-mails et navigateurs, défenses contre les malwares, "
            "récupération des données et sécurité des réseaux.\n\n"
            "Contrôles organisationnels (IG3) : sensibilisation et formation, "
            "sécurité des applications, gestion de la réponse aux incidents, "
            "tests de pénétration et red team.\n\n"
            "Évaluation du niveau de maturité actuel d'une organisation fictive "
            "avec l'outil CIS-CAT Pro et définition d'une feuille de route "
            "priorisée pour atteindre un niveau IG2 dans un délai de 12 mois."
        ),
        "theme": "audit",
        "level": "Master 2",
        "tools": "CIS Controls v8, CIS-CAT Pro, Excel, Rapport d'audit",
    },
]


def seed():
    with app.app_context():
        existing = Project.query.count()
        if existing > 0:
            print(f"⚠️  La base contient déjà {existing} projet(s).")
            confirm = input("Vider et recommencer ? (o/n) : ")
            if confirm.lower() == "o":
                Project.query.delete()
                db.session.commit()
                print("🗑️  Anciens projets supprimés.\n")
            else:
                print("❌ Opération annulée.")
                return

        count = 0
        for p in PROJECTS:
            project = Project(
                title       = p["title"],
                description = p["description"],
                theme       = p["theme"],
                level       = p["level"],
                tools       = p.get("tools", ""),
            )
            db.session.add(project)
            count += 1
            print(f"  ✅ [{p['level']:25}] {p['title'][:50]}")

        db.session.commit()
        print(f"\n🎉 {count} projets ajoutés avec succès !")
        print(f"\n  🌐 Réseaux & Sécurité : {sum(1 for p in PROJECTS if p['theme']=='reseaux')}")
        print(f"  📋 Audit & Conformité : {sum(1 for p in PROJECTS if p['theme']=='audit')}")
        print(f"  🔐 Cryptographie      : {sum(1 for p in PROJECTS if p['theme']=='cryptographie')}")
        print(f"\n  👉 Lance : python app.py")
        print(f"  👉 Admin : http://localhost:5000/admin/login\n")


if __name__ == "__main__":
    seed()