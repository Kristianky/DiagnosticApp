import { getMessage } from "./api.js";

// Shared by the search and admin pages. Store only the language preference.
const languageButton = document.querySelector("#language");
const labels = document.querySelectorAll("[data-sk]");
for (const label of labels) label.dataset.en = label.textContent;

function setLanguage(language) {
    document.documentElement.lang = language;
    languageButton.querySelector("span").textContent = language.toUpperCase();
    for (const label of labels) label.textContent = label.dataset[language];
    document.dispatchEvent(new Event("languagechange"));
}

try {
    if (localStorage.getItem("cpp2.language") === "sk") setLanguage("sk");
} catch { /* The interface also works without browser storage. */ }

languageButton.addEventListener("click", () => {
    const next = document.documentElement.lang === "en" ? "sk" : "en";
    setLanguage(next);
    try { localStorage.setItem("cpp2.language", next); } catch {}
});

// Keep navigation in the existing login script. Show feedback on an unsuccessful attempt.
document.querySelector("#LoginSubmitForm")?.addEventListener("submit", () => {
    window.setTimeout(() => { document.querySelector("#login-error").hidden = false; }, 500);
});

if (document.querySelector("#lookup")) setupSearch();

function setupSearch() {
    const input = document.querySelector("#SearchInput");
    const form = document.querySelector("#lookup");
    const recent = document.querySelector("#recent");
    const clear = document.querySelector("#clear");
    const status = document.querySelector("#Test");
    const messages = {
        en: ["Testing connection…", "API connected", "Could not reach the API."],
        sk: ["Overujem spojenie…", "API je pripojené", "Spojenie s API sa nepodarilo."]
    };
    let connection = 0;
    let codes = [];

    // Keep history limited to this tab, especially on shared terminals.
    try {
        const saved = JSON.parse(sessionStorage.getItem("cpp2.searches"));
        if (Array.isArray(saved)) codes = saved.filter(code => typeof code === "string").slice(0, 3);
    } catch {}

    function renderHistory() {
        recent.replaceChildren();
        clear.hidden = codes.length === 0;
        document.querySelector("#empty").hidden = codes.length > 0;
        for (const code of codes) {
            const button = document.createElement("button");
            button.textContent = code;
            button.addEventListener("click", () => {
                input.value = code;
                form.requestSubmit();
            });
            recent.append(button);
        }
        try { sessionStorage.setItem("cpp2.searches", JSON.stringify(codes)); } catch {}
    }

    function displayStatus() {
        status.textContent = messages[document.documentElement.lang][connection];
    }

    document.addEventListener("languagechange", displayStatus);
    document.querySelector(".example-code").addEventListener("click", () => {
        input.value = "SA-M29000";
        input.focus();
    });
    clear.addEventListener("click", () => {
        codes = [];
        renderHistory();
    });
    renderHistory();

    let latestRequest = 0;
    form.addEventListener("submit", async event => {
        event.preventDefault();
        const code = input.value.trim();
        if (!code) return;
        codes = [code, ...codes.filter(item => item !== code)].slice(0, 3);
        renderHistory();
        document.querySelector("#SearchResult").textContent = code;
        document.querySelector(".result").hidden = false;
        const request = ++latestRequest;
        connection = 0;
        displayStatus();
        // The existing /hello endpoint checks connectivity only.
        try {
            await getMessage();
            if (request === latestRequest) connection = 1;
        } catch {
            if (request === latestRequest) connection = 2;
        }
        displayStatus();
    });
}
