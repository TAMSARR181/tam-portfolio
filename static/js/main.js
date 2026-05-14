/* ═══════════════════════════════════════════════════════════════════
   Tam SARR – PORTFOLIO JS
   Animations, interactions & effets
═══════════════════════════════════════════════════════════════════ */

document.addEventListener("DOMContentLoaded", () => {

    // ── 1. NAVBAR : scroll effect + burger menu ───────────────────────
    const navbar    = document.getElementById("navbar");
    const navBurger = document.getElementById("navBurger");
    const navLinks  = document.getElementById("navLinks");

    // Effet navbar au scroll
    window.addEventListener("scroll", () => {
        if (window.scrollY > 50) {
            navbar.classList.add("scrolled");
        } else {
            navbar.classList.remove("scrolled");
        }
    });

    // Burger menu (mobile)
    if (navBurger && navLinks) {
        navBurger.addEventListener("click", () => {
            navLinks.classList.toggle("open");
            // Animer les barres du burger
            const spans = navBurger.querySelectorAll("span");
            navLinks.classList.contains("open")
                ? animateBurgerOpen(spans)
                : animateBurgerClose(spans);
        });

        // Fermer le menu au clic sur un lien
        navLinks.querySelectorAll(".nav-link").forEach(link => {
            link.addEventListener("click", () => {
                navLinks.classList.remove("open");
                animateBurgerClose(navBurger.querySelectorAll("span"));
            });
        });

        // Fermer au clic en dehors
        document.addEventListener("click", (e) => {
            if (!navbar.contains(e.target)) {
                navLinks.classList.remove("open");
                animateBurgerClose(navBurger.querySelectorAll("span"));
            }
        });
    }

    function animateBurgerOpen(spans) {
        spans[0].style.transform = "rotate(45deg) translate(5px, 5px)";
        spans[1].style.opacity   = "0";
        spans[2].style.transform = "rotate(-45deg) translate(5px, -5px)";
    }
    function animateBurgerClose(spans) {
        spans[0].style.transform = "";
        spans[1].style.opacity   = "1";
        spans[2].style.transform = "";
    }


    // ── 2. SCROLL REVEAL : apparition des éléments au scroll ─────────
    const revealElements = document.querySelectorAll(
        ".domain-card, .project-card, .skill-card, .tool-badge, " +
        ".about-block, .timeline-item, .comp-item, .admin-stat-card, " +
        ".admin-action-card, .contact-item"
    );

    const revealObserver = new IntersectionObserver((entries) => {
        entries.forEach((entry, index) => {
            if (entry.isIntersecting) {
                // Délai progressif pour chaque carte
                const delay = (index % 6) * 80;
                setTimeout(() => {
                    entry.target.style.opacity   = "1";
                    entry.target.style.transform = "translateY(0)";
                }, delay);
                revealObserver.unobserve(entry.target);
            }
        });
    }, { threshold: 0.1 });

    revealElements.forEach(el => {
        el.style.opacity   = "0";
        el.style.transform = "translateY(24px)";
        el.style.transition = "opacity 0.5s ease, transform 0.5s ease";
        revealObserver.observe(el);
    });


    // ── 3. COMPTEUR ANIMÉ (stats hero) ───────────────────────────────
    const statNumbers = document.querySelectorAll(".stat-number");

    const counterObserver = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                const el      = entry.target;
                const target  = el.textContent.trim();
                const isNum   = /^\d+/.test(target);

                if (isNum) {
                    const num      = parseInt(target);
                    const suffix   = target.replace(/\d+/, "");
                    const duration = 1200;
                    const step     = Math.ceil(num / (duration / 16));
                    let current    = 0;

                    const timer = setInterval(() => {
                        current = Math.min(current + step, num);
                        el.textContent = current + suffix;
                        if (current >= num) clearInterval(timer);
                    }, 16);
                }
                counterObserver.unobserve(el);
            }
        });
    }, { threshold: 0.5 });

    statNumbers.forEach(el => counterObserver.observe(el));


    // ── 4. FLASH MESSAGES : fermeture automatique ────────────────────
    const flashMessages = document.querySelectorAll(".flash");
    flashMessages.forEach(flash => {
        setTimeout(() => {
            flash.style.transition = "opacity 0.5s ease, transform 0.5s ease";
            flash.style.opacity    = "0";
            flash.style.transform  = "translateX(20px)";
            setTimeout(() => flash.remove(), 500);
        }, 5000);
    });


    // ── 5. FORMULAIRE CONTACT : validation live ───────────────────────
    const contactForm = document.querySelector(".contact-form");
    if (contactForm) {
        const inputs = contactForm.querySelectorAll("input, textarea");

        inputs.forEach(input => {
            input.addEventListener("blur", () => validateField(input));
            input.addEventListener("input", () => clearError(input));
        });

        contactForm.addEventListener("submit", (e) => {
            let valid = true;
            inputs.forEach(input => {
                if (!validateField(input)) valid = false;
            });
            if (!valid) e.preventDefault();
        });
    }

    function validateField(input) {
        const value = input.value.trim();
        let error   = "";

        if (!value) {
            error = "Ce champ est requis.";
        } else if (input.type === "email" && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(value)) {
            error = "Adresse email invalide.";
        }

        if (error) {
            showFieldError(input, error);
            return false;
        }
        clearError(input);
        return true;
    }

    function showFieldError(input, message) {
        clearError(input);
        input.style.borderColor = "var(--red)";
        const err = document.createElement("span");
        err.className   = "field-error";
        err.textContent = message;
        err.style.cssText = `
            display: block;
            color: #fca5a5;
            font-size: 0.75rem;
            margin-top: 4px;
            font-family: var(--font-mono);
        `;
        input.parentNode.appendChild(err);
    }

    function clearError(input) {
        input.style.borderColor = "";
        const err = input.parentNode.querySelector(".field-error");
        if (err) err.remove();
    }


    // ── 6. SMOOTH SCROLL pour les ancres ────────────────────────────
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener("click", (e) => {
            const target = document.querySelector(anchor.getAttribute("href"));
            if (target) {
                e.preventDefault();
                const offset = target.getBoundingClientRect().top
                             + window.scrollY
                             - 90; // hauteur navbar
                window.scrollTo({ top: offset, behavior: "smooth" });
            }
        });
    });


    // ── 7. CARDS : effet lueur au hover ──────────────────────────────
    document.querySelectorAll(
        ".project-card, .domain-card, .skill-card, .admin-action-card"
    ).forEach(card => {
        card.addEventListener("mousemove", (e) => {
            const rect = card.getBoundingClientRect();
            const x    = ((e.clientX - rect.left) / rect.width)  * 100;
            const y    = ((e.clientY - rect.top)  / rect.height) * 100;
            card.style.setProperty("--mouse-x", `${x}%`);
            card.style.setProperty("--mouse-y", `${y}%`);
        });
    });


    // ── 8. ACTIVE NAV LINK au scroll ────────────────────────────────
    const sections  = document.querySelectorAll("section[id]");
    const navItems  = document.querySelectorAll(".nav-link");

    if (sections.length > 0) {
        const sectionObserver = new IntersectionObserver((entries) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    const id = entry.target.getAttribute("id");
                    navItems.forEach(link => {
                        link.classList.toggle(
                            "active",
                            link.getAttribute("href") === `#${id}`
                        );
                    });
                }
            });
        }, { threshold: 0.5 });

        sections.forEach(section => sectionObserver.observe(section));
    }


    // ── 9. ADMIN TABLE : confirmation suppression ────────────────────
    document.querySelectorAll("form[onsubmit]").forEach(form => {
        form.addEventListener("submit", (e) => {
            const confirmed = confirm("Êtes-vous sûr de vouloir supprimer cet élément ?");
            if (!confirmed) e.preventDefault();
        });
    });


    // ── 10. BARRES DE LANGUES : animation au scroll ──────────────────
    const langFills = document.querySelectorAll(".lang-fill");

    const langObserver = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                const el    = entry.target;
                const width = el.style.width;
                el.style.width      = "0%";
                el.style.transition = "width 1s ease";
                setTimeout(() => { el.style.width = width; }, 100);
                langObserver.unobserve(el);
            }
        });
    }, { threshold: 0.5 });

    langFills.forEach(el => langObserver.observe(el));


    // ── 11. BOUTON RETOUR EN HAUT ────────────────────────────────────
    const backToTop = document.createElement("button");
    backToTop.innerHTML   = '<i class="fas fa-chevron-up"></i>';
    backToTop.title       = "Retour en haut";
    backToTop.style.cssText = `
        position: fixed;
        bottom: 32px;
        right: 32px;
        width: 44px;
        height: 44px;
        border-radius: 50%;
        background: var(--blue);
        border: none;
        color: white;
        font-size: 1rem;
        cursor: pointer;
        display: none;
        align-items: center;
        justify-content: center;
        z-index: 999;
        box-shadow: 0 4px 20px rgba(59,130,246,0.4);
        transition: all 0.3s ease;
    `;
    document.body.appendChild(backToTop);

    window.addEventListener("scroll", () => {
        backToTop.style.display = window.scrollY > 400 ? "flex" : "none";
    });

    backToTop.addEventListener("click", () => {
        window.scrollTo({ top: 0, behavior: "smooth" });
    });
    backToTop.addEventListener("mouseenter", () => {
        backToTop.style.transform = "translateY(-4px)";
    });
    backToTop.addEventListener("mouseleave", () => {
        backToTop.style.transform = "";
    });


    // ── 12. FILTRE PROJETS : animation douce ─────────────────────────
    const filterBtns = document.querySelectorAll(".filter-btn");
    filterBtns.forEach(btn => {
        btn.addEventListener("click", () => {
            const themeSections = document.querySelectorAll(".theme-section");
            themeSections.forEach(section => {
                section.style.transition = "opacity 0.3s ease";
                section.style.opacity    = "0";
                setTimeout(() => {
                    section.style.opacity = "1";
                }, 300);
            });
        });
    });


    // ── 13. COPIER EMAIL au clic ──────────────────────────────────────
    document.querySelectorAll('a[href^="mailto:"]').forEach(link => {
        link.addEventListener("click", (e) => {
            const email = link.href.replace("mailto:", "");
            if (navigator.clipboard) {
                navigator.clipboard.writeText(email).then(() => {
                    showToast("Email copié : " + email);
                });
            }
        });
    });

    function showToast(message) {
        const toast = document.createElement("div");
        toast.textContent = message;
        toast.style.cssText = `
            position: fixed;
            bottom: 90px;
            right: 32px;
            background: var(--bg-card);
            border: 1px solid var(--border);
            color: var(--text-primary);
            padding: 12px 20px;
            border-radius: 10px;
            font-size: 0.85rem;
            z-index: 9999;
            animation: slideIn 0.3s ease;
            font-family: var(--font-mono);
            box-shadow: var(--shadow-md);
        `;
        document.body.appendChild(toast);
        setTimeout(() => toast.remove(), 3000);
    }


    // ── 14. CONSOLE MESSAGE (easter egg développeur) ─────────────────
    console.log(`
    ╔══════════════════════════════════════════╗
    ║   Tam SARR – Portfolio Cybersécurité   ║
    ║   M2 TDSI – Cryptographie & Sécurité     ║
    ║                                          ║
    ║   Stack : Flask + SQLite + CSS/JS        ║
    ║   Contact : tamsarr750@gmail.com       ║
    ╚══════════════════════════════════════════╝
    `);

});