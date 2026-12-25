(() => {
  "use strict";

  const id = "G-8HFP8G0RFW";
  const domain = "fppericiasjudiciais.com.br";
  const origin = "https://" + domain;
  const key = "fp_analytics_consent_v1";
  const disabled = "ga-disable-" + id;
  const events = new Set([
    "click_whatsapp", "click_email", "click_contact_cta", "gabi_chat_start", "gabi_contact_referral",
    "gabi_callback_request", "contact_form_submit"
  ]);
  // Public values from the subject select in contato.html; no free-text queries.
  const contactAreas = new Set([
    "Computação Forense",
    "Perícia em WhatsApp",
    "Grafoscopia",
    "Documentoscopia",
    "Assinaturas Digitais e Eletrônicas",
    "Perícia em Tecnologia da Informação",
    "Assistência Técnica Pericial",
    "Parecer Técnico Pericial",
    "Não sei informar"
]);
  const canonical = document.querySelector('link[rel="canonical"]')?.href;
  const referrer = document.referrer;
  const channel = typeof BroadcastChannel === "function" ? new BroadcastChannel(key) : null;
  let choice = null;
  let frame;
  let track;
  let pending = [];
  let panel;
  let opener;

  window[disabled] = true;

  function storageChoice() {
    try {
      const local = localStorage.getItem(key);
      const cookie = document.cookie.split("; ").find(value => value.startsWith(key + "="))?.split("=")[1];
      if (local === "no" || cookie === "no") return "no";
      return local === "yes" && cookie === "yes" ? "yes" : null;
    } catch {
      return null;
    }
  }

  function storeChoice(value) {
    const secure = location.protocol === "https:" ? "; Secure" : "";
    try {
      document.cookie = key + "=" + value + "; Path=/; Max-Age=15552000; SameSite=Lax" + secure;
    } catch {}
    try {
      localStorage.setItem(key, value);
    } catch {}
    return storageChoice() === value;
  }

  function allowedInternalUrl(value) {
    try {
      const url = new URL(value);
      if (url.origin !== origin || url.username || url.password || value.includes("#")) return false;
      if (!value.includes("?")) return true;
      if (url.pathname !== "/contato.html" || !/^\?area=[^&]+$/.test(url.search)) return false;
      const parameters = [...url.searchParams];
      return parameters.length === 1 && parameters[0][0] === "area" && contactAreas.has(parameters[0][1]);
    } catch {
      return false;
    }
  }

  function allowedPage() {
    if (location.origin !== origin || !canonical || !canonical.startsWith(origin + "/")) return false;
    if (!allowedInternalUrl(location.href) || /[?#]/.test(canonical)) return false;
    if (/[?#]/.test(referrer) && !allowedInternalUrl(referrer)) return false;
    const canonicalPath = new URL(canonical).pathname;
    return location.pathname === canonicalPath || location.pathname.replace(/\/index\.html$/, "/") === canonicalPath;
  }

  function safeReferrer() {
    try {
      const url = new URL(referrer);
      if (url.protocol === "https:" && /^(?:(?:www\.)?(?:google\.com(?:\.br)?|bing\.com|duckduckgo\.com|linkedin\.com|facebook\.com|instagram\.com)|search\.yahoo\.com|br\.search\.yahoo\.com)$/.test(url.hostname)) {
        return url.origin + "/";
      }
    } catch {}
    return referrer ? origin + "/" : "";
  }

  function removeAnalyticsCookies() {
    const names = document.cookie.split(";").map(value => value.trim().split("=")[0])
      .filter(name => /^_ga(?:_[A-Za-z0-9]+)?$/.test(name));
    const segments = location.pathname.split("/");
    const paths = new Set(["/", location.pathname]);
    for (let index = 1; index < segments.length; index++) {
      const prefix = segments.slice(0, index + 1).join("/");
      if (prefix) {
        paths.add(prefix);
        paths.add(prefix.replace(/\/$/, "") + "/");
      }
    }
    const domains = ["", "; Domain=" + location.hostname];
    if (location.hostname.endsWith("." + domain)) domains.push("; Domain=" + domain);
    const secure = location.protocol === "https:" ? "; Secure" : "";
    for (const name of names) {
      for (const path of paths) {
        for (const scope of domains) {
          document.cookie = name + "=; Path=" + path + scope + "; Max-Age=0; SameSite=Lax" + secure;
        }
      }
    }
  }

  function stop() {
    window[disabled] = true;
    if (frame) {
      frame.contentWindow[disabled] = true;
      frame.remove();
      frame = undefined;
      track = undefined;
      pending = [];
    }
  }

  function sync() {
    const accepted = choice === "yes" && storageChoice() === "yes";
    if (!accepted || !allowedPage()) {
      stop();
      if (!accepted) {
        try { removeAnalyticsCookies(); } catch {}
      }
      return;
    }
    if (frame) return;

    // Isolate the tag from site forms and the chat, and discard its queue on revocation.
    frame = document.createElement("iframe");
    frame.hidden = true;
    frame.title = "Medição de audiência";
    frame.referrerPolicy = "no-referrer";
    frame.src = "/assets/analytics-frame.html";
    const container = frame;
    frame.addEventListener("load", () => {
      if (frame === container) configure(container);
    }, { once: true });
    document.body.append(frame);
    window[disabled] = false;
  }

  function configure(container) {
    const analytics = container.contentWindow;
    analytics.history.replaceState(null, "", canonical);
    const analyticsDocument = container.contentDocument;
    analyticsDocument.title = document.title;
    const sanitizedReferrer = safeReferrer();
    Object.defineProperty(analyticsDocument, "referrer", { value: sanitizedReferrer });
    analytics.dataLayer = [];
    analytics.gtag = function () { analytics.dataLayer.push(arguments); };
    analytics.gtag("consent", "default", {
      analytics_storage: "granted", ad_storage: "denied",
      ad_user_data: "denied", ad_personalization: "denied"
    });
    analytics.gtag("js", new Date());
    const page = {
      page_location: canonical, page_referrer: sanitizedReferrer, page_title: document.title
    };
    analytics.gtag("set", page);
    analytics.gtag("config", id, {
      send_page_view: true, allow_google_signals: false,
      allow_ad_personalization_signals: false, cookie_domain: domain, cookie_path: "/", ...page
    });
    track = name => analytics.gtag("event", name, { ...page, send_to: id });
    pending.forEach(track);
    pending = [];
    const script = container.contentDocument.createElement("script");
    script.async = true;
    script.referrerPolicy = "no-referrer";
    script.src = "https://www.googletagmanager.com/gtag/js?id=" + id;
    script.addEventListener("error", stop);
    container.contentDocument.head.append(script);
  }

  window.fpAnalyticsEvent = name => {
    if (choice !== "yes" || storageChoice() !== "yes" || !allowedPage()) {
      stop();
      return;
    }
    if (!events.has(name)) return;
    if (track) track(name);
    else if (frame && pending.length < 20) pending.push(name);
  };

  document.addEventListener("click", event => {
    const link = event.target.closest?.("a[href]");
    const href = link?.getAttribute("href") || "";
    if (link?.hasAttribute("data-contact-intent") && href.startsWith("/contato.html?area=")) {
      window.fpAnalyticsEvent("click_contact_cta");
    }
    if (/^mailto:/i.test(href)) window.fpAnalyticsEvent("click_email");
    if (/^https:\/\/(wa\.me|api\.whatsapp\.com)\//i.test(href)) {
      window.fpAnalyticsEvent("click_whatsapp");
    }
  });

  const stylesheet = document.createElement("link");
  stylesheet.rel = "stylesheet";
  stylesheet.href = "/assets/css/analytics.css?v=20261225-cls";
  document.head.append(stylesheet);

  const footer = document.querySelector("footer");
  let legal = footer?.querySelector(".footer-legal");
  if (!legal) {
    legal = document.createElement("div");
    legal.className = "footer-legal";
    (footer?.querySelector(".footer-inner") || footer || document.body).append(legal);
  }

  const button = document.createElement("button");
  button.type = "button";
  button.className = "fp-cookie-link";
  button.textContent = "Preferências de cookies";
  button.setAttribute("aria-controls", "fp-cookie-panel");
  button.setAttribute("aria-expanded", "false");
  if (legal.childElementCount) {
    const separator = document.createElement("span");
    separator.className = "footer-legal-separator";
    separator.setAttribute("aria-hidden", "true");
    separator.textContent = "|";
    legal.append(separator);
  }
  legal.append(button);

  function closePanel(returnFocus = false) {
    panel?.remove();
    panel = undefined;
    button.setAttribute("aria-expanded", "false");
    if (returnFocus) opener?.focus();
    opener = undefined;
  }

  function openPanel(initial = false) {
    if (panel) closePanel();
    opener = initial ? null : button;
    panel = document.createElement("section");
    panel.id = "fp-cookie-panel";
    // Reserve no layout space even while the stylesheet is still loading.
    panel.style.position = "fixed";
    panel.style.inset = "auto 0 0";
    panel.style.zIndex = "110";
    panel.style.padding = "0";
    panel.style.backgroundColor = "#102641";
    panel.style.color = "#fff";
    panel.setAttribute("aria-labelledby", "fp-cookie-title");
    panel.innerHTML = `
      <div class="fp-cookie-panel-inner">
        <div>
          <h2 id="fp-cookie-title" tabindex="-1">Preferências de cookies</h2>
          <p>Com sua autorização, usamos o Google Analytics para medir visitas e interações no site. Você pode alterar a escolha a qualquer momento.</p>
          <p class="fp-cookie-status" role="status"></p>
        </div>
        <div class="fp-cookie-actions">
          <button type="button" data-choice="no">Recusar análise</button>
          <button type="button" data-choice="yes">Aceitar análise</button>
        </div>
      </div>`;
    const status = panel.querySelector(".fp-cookie-status");
    if (!initial && choice) {
      status.textContent = choice === "yes" ? "Medição autorizada." : "Medição desativada.";
      panel.querySelector('[data-choice="no"]').textContent =
        choice === "yes" ? "Revogar consentimento" : "Manter desativada";
    }
    panel.addEventListener("click", event => {
      const value = event.target.dataset.choice;
      if (!value) return;
      if (value === "no") stop();
      const saved = storeChoice(value);
      choice = saved && value === "yes" ? "yes" : "no";
      channel?.postMessage(choice);
      sync();
      if (saved) closePanel(true);
      else status.textContent = "O navegador não salvou a preferência. A medição está desativada.";
    });
    panel.addEventListener("keydown", event => {
      if (event.key === "Escape" && opener) closePanel(true);
    });
    button.setAttribute("aria-expanded", "true");
    if (initial) {
      const main = document.querySelector("main");
      if (main) main.before(panel);
      else document.body.prepend(panel);
    } else {
      legal.after(panel);
      panel.querySelector("h2").focus();
    }
  }

  function refreshChoice() {
    choice = storageChoice();
    sync();
    if (choice && !opener) closePanel();
  }

  button.addEventListener("click", () => {
    if (panel && opener) closePanel(true);
    else openPanel();
  });
  window.addEventListener("storage", event => {
    if (event.key === key || event.key === null) refreshChoice();
  });
  channel?.addEventListener("message", event => {
    if (event.data === "no") {
      choice = "no";
      sync();
      if (!opener) closePanel();
    } else if (event.data === "yes") refreshChoice();
  });
  for (const event of ["pageshow", "focus", "hashchange", "popstate"]) {
    window.addEventListener(event, sync);
  }

  choice = storageChoice();
  sync();
  if (!choice) openPanel(true);
})();
