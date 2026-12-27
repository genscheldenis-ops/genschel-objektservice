"use strict";
(() => {
  const menu = document.querySelector(".menu-button");
  const nav = document.querySelector("#main-nav");
  function setMenu(open) {
    if (!menu || !nav) return;
    nav.classList.toggle("open", open);
    menu.setAttribute("aria-expanded", String(open));
  }
  if (menu && nav) {
    menu.addEventListener("click", () => setMenu(menu.getAttribute("aria-expanded") !== "true"));
    nav.querySelectorAll("a").forEach(a => a.addEventListener("click", () => setMenu(false)));
    document.addEventListener("keydown", e => { if (e.key === "Escape") setMenu(false); });
  }

  function initContact() {
    const form = document.querySelector("#request-form");
    if (!form || form.dataset.ready) return;
    form.dataset.ready = "true";
    form.querySelector('button[type="submit"]').disabled = false;
    form.addEventListener("submit", e => {
      e.preventDefault();
      if (!form.reportValidity()) return;
      const d = new FormData(form);
      const subject = "Reinigungsanfrage – " + d.get("Leistung");
      const message = ["Guten Tag,", "", "ich interessiere mich für folgende Reinigungsleistung: " + d.get("Leistung"),
        "Name / Unternehmen: " + d.get("Name"), "Ort: " + d.get("Ort"),
        "E-Mail: " + d.get("E-Mail"), "Telefon: " + (d.get("Telefon") || "Nicht angegeben"),
        "", "Weitere Angaben: " + (d.get("Nachricht") || "Keine"), "", "Mit freundlichen Grüßen", d.get("Name")].join("\n");
      window.location.href = "mailto:" + form.dataset.email + "?subject=" + encodeURIComponent(subject) + "&body=" + encodeURIComponent(message);
      document.querySelector("#form-status").textContent = "Ihre E-Mail wird im E-Mail-Programm vorbereitet. Bitte senden Sie sie dort ab.";
    });
  }

  function initPlanner() {
    const planner = document.querySelector("#cleaning-planner");
    if (!planner || planner.dataset.ready) return;
    planner.dataset.ready = "true";
    const service = planner.querySelector("#planner-service");
    const options = Array.from(service.options);
    const audienceText = { business: "Unternehmen / Gewerbe", senior: "Seniorenhaushalt" };
    const defaultService = { business: "Unterhaltsreinigung", senior: "Haushaltsreinigung für Senioren" };
    const summaryAudience = document.querySelector("#planner-summary-audience");
    const summaryService = document.querySelector("#planner-summary-service");
    const summaryFrequency = document.querySelector("#planner-summary-frequency");

    function current() {
      const data = new FormData(planner);
      return { audience: data.get("audience") || "business", service: service.value,
        frequency: data.get("frequency") || "Regelmäßig" };
    }
    function sync(changeAudience = false) {
      const state = current();
      for (const opt of options) {
        const suitable = opt.dataset.audience === "both" || opt.dataset.audience === state.audience;
        opt.disabled = !suitable;
        opt.hidden = !suitable;
      }
      if (changeAudience || !service.selectedOptions.length || service.selectedOptions[0].disabled)
        service.value = defaultService[state.audience];
      summaryAudience.textContent = audienceText[state.audience];
      summaryService.textContent = service.selectedOptions[0]?.textContent || "Noch offen";
      summaryFrequency.textContent = state.frequency;
    }
    planner.addEventListener("change", e => sync(e.target.name === "audience"));
    sync();
    planner.querySelector("button[type=submit]").disabled = false;
    planner.addEventListener("submit", e => {
      e.preventDefault();
      const state = current();
      const contactService = document.querySelector("#request-service");
      const message = document.querySelector("#request-message");
      const name = document.querySelector("#request-name");
      const status = document.querySelector("#form-status");
      const requestArea = document.querySelector("#kontakt");
      if (!contactService || !message || !requestArea) return;
      contactService.value = state.service;
      const newPrefix = "Kundengruppe: " + audienceText[state.audience] + "\nReinigungsintervall: " + state.frequency + "\n";
      const oldPrefix = message.dataset.plannerPrefix || "";
      const remaining = oldPrefix && message.value.startsWith(oldPrefix) ? message.value.slice(oldPrefix.length).replace(/^\n+/, "") : message.value;
      message.value = newPrefix + (remaining ? "\n" + remaining : "");
      message.dataset.plannerPrefix = newPrefix;
      status.textContent = "Ihre Auswahl wurde übernommen. Ergänzen Sie bitte Ihre Kontaktdaten.";
      name?.focus({ preventScroll: true });
      requestArea.scrollIntoView({ block: "start" });
    });
  }
  function initMetrics() {
    const section = document.querySelector(".metrics-section");
    if (!section || section.dataset.ready) return;
    section.dataset.ready = "true";
    const counters = Array.from(section.querySelectorAll(".count-up"));
    if (!counters.length || matchMedia("(prefers-reduced-motion: reduce)").matches) return;
    const run = () => {
      const start = performance.now(), duration = 1350;
      const frame = now => {
        const t = Math.min(1, (now - start) / duration);
        const ease = 1 - Math.pow(1-t, 3);
        counters.forEach(el => {
          const value = Number(el.dataset.count);
          el.textContent = String(Math.round(value * ease));
        });
        if (t < 1) requestAnimationFrame(frame);
      };
      counters.forEach(el => {el.textContent = "0";});
      requestAnimationFrame(frame);
    };
    if (!("IntersectionObserver" in window)) {run(); return;}
    const observer = new IntersectionObserver(entries => {
      if (entries.some(e => e.isIntersecting)) {
        observer.disconnect();
        run();
      }
    }, {threshold: 0.18});
    observer.observe(section);
  }
  const header = document.querySelector(".site-header");
  function updateHeader() {
    if (!header) return;
    header.classList.toggle("header-scrolled", window.scrollY > 32);
    const plannerSection = document.querySelector(".home-page #reinigungsplaner");
    const seniorSection = document.querySelector(".home-page #senioren");
    const headerBottom = header.getBoundingClientRect().bottom;
    const darkStart = plannerSection && plannerSection.getBoundingClientRect().top <= headerBottom + 32;
    const darkEnd = seniorSection && seniorSection.getBoundingClientRect().top <= headerBottom + 32;
    header.classList.toggle("header-dark", Boolean(darkStart && !darkEnd));
  }
  window.addEventListener("scroll", updateHeader, { passive: true });
  window.addEventListener("resize", updateHeader, { passive: true });
  function initPage() { updateHeader(); initContact(); initPlanner(); initMetrics(); }
  window.GenschelSite = { initPage, setMenu };
  initPage();
})();
