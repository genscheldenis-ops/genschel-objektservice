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


/* Version 9: decorative bubbles are isolated from all content and controls.
   Pause outside the gallery, honor the operating system's motion preference,
   and give visitors a local pause/resume control. */
(() => {
  const section = document.querySelector(".home-page #leistungen.service-gallery");
  const footer = section?.querySelector(".gallery-foot");
  if (!section || !footer || section.classList.contains("bubbles-ready")) return;
  const reduced = window.matchMedia("(prefers-reduced-motion: reduce)");
  const layer = document.createElement("div");
  layer.className = "gallery-bubbles";
  layer.setAttribute("aria-hidden", "true");
  // Keep the larger bubbles near the outside edges, with a few in the spaces between cards.
  // [diameter, desktop lane, mobile lane, opacity, speed factor, phase, drift in px]
  const bubbles = [
    [152, "0.5%", "-43px", .63, 1.13, .12, 14],
    [65, "4.5%", "-17px", .72, .87, .43, -9],
    [48, "1.1%", "-12px", .70, .96, .77, 12],
    [96, "2.5%", "-30px", .65, 1.05, .61, -13],
    [124, "calc(100% - 126px)", "calc(100% - 28px)", .63, 1.18, .16, -16],
    [65, "calc(100% - 43px)", "calc(100% - 22px)", .72, .93, .49, 8],
    [43, "calc(100% - 80px)", "calc(100% - 25px)", .75, .83, .91, 13],
    [91, "calc(100% - 100px)", "calc(100% - 38px)", .64, 1.04, .72, -12],
    [44, "calc(50% - min(16.1%, 207px) - 22px)", "-16px", .69, .96, .34, 9],
    [32, "calc(50% + min(16.1%, 207px) - 16px)", "calc(100% - 16px)", .73, .86, .54, -7],
    [79, "calc(50% - min(16.1%, 207px) - 40px)", "-22px", .63, 1.12, .84, 15],
    [72, "calc(50% + min(16.1%, 207px) - 36px)", "calc(100% - 20px)", .66, 1.09, .04, -12],
    [52, "1.9%", "-11px", .68, 1.01, .28, 8],
    [59, "calc(100% - 58px)", "calc(100% - 15px)", .71, .92, .64, -8]
  ];
  const flights = bubbles.map(([size, lane, mobileLane, opacity, factor, phase, drift]) => {
    const bubble = document.createElement("span");
    bubble.className = "bubble-flight";
    bubble.style.setProperty("--bubble-size", size + "px");
    bubble.style.setProperty("--bubble-lane", lane);
    bubble.style.setProperty("--bubble-mobile-lane", mobileLane);
    bubble.style.setProperty("--bubble-opacity", String(opacity));
    bubble.style.setProperty("--bubble-drift", drift + "px");
    layer.appendChild(bubble);
    return { bubble, factor, phase };
  });
  const control = document.createElement("button");
  control.type = "button";
  control.className = "bubble-toggle";
  control.textContent = "Animation pausieren";
  footer.insertBefore(control, footer.lastElementChild);
  section.prepend(layer);
  let paused = false;
  let visible = !("IntersectionObserver" in window);
  function setTiming() {
    // Roughly constant upward speed even when the cards form a long mobile column.
    const baseDuration = Math.max(26, section.clientHeight / 43);
    for (const { bubble, factor, phase } of flights) {
      const duration = baseDuration * factor;
      bubble.style.setProperty("--bubble-duration", duration.toFixed(2) + "s");
      bubble.style.setProperty("--bubble-delay", (-duration * phase).toFixed(2) + "s");
    }
  }
  function sync() {
    section.classList.toggle("bubbles-ready", !reduced.matches);
    section.classList.toggle("bubbles-running", visible && !document.hidden && !reduced.matches);
    section.classList.toggle("bubbles-paused", paused);
    layer.hidden = reduced.matches;
    control.hidden = reduced.matches;
    control.textContent = paused ? "Animation fortsetzen" : "Animation pausieren";
  }
  control.addEventListener("click", () => { paused = !paused; sync(); });
  reduced.addEventListener?.("change", sync);
  document.addEventListener("visibilitychange", sync);
  if ("ResizeObserver" in window) new ResizeObserver(setTiming).observe(section);
  else window.addEventListener("resize", setTiming, { passive: true });
  if ("IntersectionObserver" in window) {
    new IntersectionObserver(entries => {
      visible = entries.some(entry => entry.isIntersecting);
      sync();
    }).observe(section);
  }
  setTiming();
  sync();
})();
