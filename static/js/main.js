
// =========================================================
// TOILETCORP INDUSTRIES
// Vulnerable Web Security Lab
// Main JavaScript
// =========================================================

document.addEventListener("DOMContentLoaded", () => {
    "use strict";

    const $ = (selector) => document.querySelector(selector);
    const $$ = (selector) => document.querySelectorAll(selector);

    // -----------------------------------------------------
    // Toast notifications
    // -----------------------------------------------------

    function showToast(message, type = "success") {
        let toast = $("#toast");

        if (!toast) {
            toast = document.createElement("div");
            toast.id = "toast";
            document.body.appendChild(toast);
        }

        toast.className = `toast toast-${type}`;
        toast.textContent = message;
        toast.style.cssText = `
            position: fixed;
            bottom: 25px;
            right: 25px;
            z-index: 9999;
            padding: 15px 22px;
            background: #121916;
            color: #a3ff6f;
            border: 1px solid #26332b;
            border-radius: 10px;
            font-family: Inter, sans-serif;
            font-size: 13px;
            box-shadow: 0 10px 35px rgba(0,0,0,.4);
            opacity: 0;
            transform: translateY(15px);
            transition: .25s ease;
        `;

        requestAnimationFrame(() => {
            toast.style.opacity = "1";
            toast.style.transform = "translateY(0)";
        });

        clearTimeout(toast.timer);

        toast.timer = setTimeout(() => {
            toast.style.opacity = "0";
            toast.style.transform = "translateY(15px)";
        }, 3000);
    }

    // -----------------------------------------------------
    // Copy code blocks
    // -----------------------------------------------------

    $$("pre").forEach((block) => {
        if (block.querySelector(".copy-code-btn")) return;

        const button = document.createElement("button");
        button.textContent = "COPIAR";
        button.className = "copy-code-btn";

        button.style.cssText = `
            float: right;
            padding: 6px 12px;
            background: #a3ff6f;
            color: #080b0a;
            border: none;
            border-radius: 5px;
            font-size: 10px;
            font-weight: 800;
            margin-bottom: 10px;
        `;

        button.addEventListener("click", async () => {
            const text = block.innerText.replace("COPIAR", "").trim();

            try {
                await navigator.clipboard.writeText(text);
                button.textContent = "COPIADO!";
                showToast("Código copiado!");
            } catch {
                showToast("Não foi possível copiar.", "error");
            }

            setTimeout(() => {
                button.textContent = "COPIAR";
            }, 2000);
        });

        block.prepend(button);
    });

    // -----------------------------------------------------
    // Form loading feedback
    // -----------------------------------------------------

    $$("form").forEach((form) => {
        form.addEventListener("submit", () => {
            const submitButton = form.querySelector(
                'button[type="submit"], input[type="submit"]'
            );

            if (!submitButton) return;

            if (submitButton.dataset.noLoading === "true") return;

            submitButton.dataset.originalText =
                submitButton.textContent || submitButton.value;

            submitButton.disabled = true;

            if (submitButton.tagName === "BUTTON") {
                submitButton.textContent = "PROCESSANDO...";
            } else {
                submitButton.value = "PROCESSANDO...";
            }
        });
    });

    // -----------------------------------------------------
    // Search input feedback
    // -----------------------------------------------------

    const searchInput = $('input[name="q"]');

    if (searchInput) {
        searchInput.addEventListener("input", () => {
            searchInput.style.borderColor =
                searchInput.value.length > 0
                    ? "#a3ff6f"
                    : "#26332b";
        });
    }

    // -----------------------------------------------------
    // Password visibility toggle
    // -----------------------------------------------------

    $$('input[type="password"]').forEach((passwordInput) => {
        const wrapper = passwordInput.parentElement;

        if (!wrapper) return;

        const toggle = document.createElement("button");

        toggle.type = "button";
        toggle.textContent = "MOSTRAR";
        toggle.style.cssText = `
            margin-top: 8px;
            background: transparent;
            color: #a3ff6f;
            border: none;
            font-size: 11px;
            font-weight: 700;
        `;

        toggle.addEventListener("click", () => {
            const visible = passwordInput.type === "text";

            passwordInput.type = visible ? "password" : "text";
            toggle.textContent = visible ? "MOSTRAR" : "OCULTAR";
        });

        wrapper.appendChild(toggle);
    });

    // -----------------------------------------------------
    // Confirm destructive actions
    // -----------------------------------------------------

    $$("[data-confirm]").forEach((element) => {
        element.addEventListener("click", (event) => {
            const message =
                element.dataset.confirm ||
                "Deseja realmente continuar?";

            if (!confirm(message)) {
                event.preventDefault();
            }
        });
    });

    // -----------------------------------------------------
    // Character counter for textareas
    // -----------------------------------------------------

    $$("textarea[maxlength]").forEach((textarea) => {
        const maxLength = Number(textarea.maxLength);

        const counter = document.createElement("div");

        counter.style.cssText = `
            text-align: right;
            color: #667269;
            font-size: 11px;
            margin-top: 5px;
        `;

        textarea.parentElement.appendChild(counter);

        function updateCounter() {
            counter.textContent =
                `${textarea.value.length}/${maxLength} caracteres`;
        }

        textarea.addEventListener("input", updateCounter);
        updateCounter();
    });

    // -----------------------------------------------------
    // Smooth scroll
    // -----------------------------------------------------

    $$('a[href^="#"]').forEach((link) => {
        link.addEventListener("click", (event) => {
            const target = $(link.getAttribute("href"));

            if (!target) return;

            event.preventDefault();

            target.scrollIntoView({
                behavior: "smooth",
                block: "start"
            });
        });
    });

    // -----------------------------------------------------
    // Product card animation
    // -----------------------------------------------------

    $$(".product-card").forEach((card, index) => {
        card.style.opacity = "0";
        card.style.transform = "translateY(15px)";

        setTimeout(() => {
            card.style.transition = "opacity .4s ease, transform .4s ease";
            card.style.opacity = "1";
            card.style.transform = "translateY(0)";
        }, index * 100);
    });

    // -----------------------------------------------------
    // Console banner
    // -----------------------------------------------------

    console.log(
        "%c TOILETCORP INDUSTRIES ",
        "background:#a3ff6f;color:#080b0a;font-weight:900;padding:8px;"
    );

    console.log(
        "%c Vulnerable Web Security Lab ",
        "color:#a3ff6f;font-size:12px;font-weight:bold;"
    );

    console.log(
        "%c Ambiente de treinamento local. ",
        "color:#9aa69d;font-size:11px;"
    );

    // -----------------------------------------------------
    // Footer year
    // -----------------------------------------------------

    const yearElement = $("#currentYear");

    if (yearElement) {
        yearElement.textContent = new Date().getFullYear();
    }

});
