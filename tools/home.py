"""Homepage and first-party enquiry planner used by the static generator."""

def planner(services, esc):
    opts="".join(f'<option value="{esc(s["title"])}" data-audience="{"senior" if s["slug"]=="seniorenreinigung" else "both" if s["slug"] in ("glasreinigung","grundreinigung","teppichreinigung") else "business"}">{esc(s["title"])}</option>' for s in services)
    return f'''<section class="section planner-section" id="reinigungsplaner">
      <div class="container planner-shell">
        <div class="planner-intro"><span class="planner-kicker"><span class="planner-dot"></span>Reinigungsplaner</span>
          <h2>Was möchten Sie reinigen lassen?</h2>
          <p>Wählen Sie Ihren Bedarf aus. Wir übernehmen die Angaben direkt in Ihre Angebotsanfrage.</p>
          <div class="planner-summary" aria-live="polite">
            <div class="summary-label">Ihre Auswahl</div>
            <div id="planner-summary-audience">Unternehmen / Gewerbe</div>
            <div id="planner-summary-service">Unterhaltsreinigung</div>
            <div id="planner-summary-frequency">Regelmäßig</div>
          </div>
        </div>
        <form class="planner-form" id="cleaning-planner">
          <fieldset><legend>Für wen suchen Sie eine Reinigung?</legend>
            <div class="choice-grid">
              <label class="choice"><input type="radio" name="audience" value="business" checked><span><strong>Unternehmen</strong><small>Gewerbeobjekte und Immobilien</small></span></label>
              <label class="choice"><input type="radio" name="audience" value="senior"><span><strong>Seniorenhaushalt</strong><small>Reinigung im eigenen Zuhause</small></span></label>
            </div>
          </fieldset>
          <div class="field"><label for="planner-service">Welche Leistung benötigen Sie?</label>
            <select id="planner-service" name="service">{opts}<option value="Sonstige Anfrage" data-audience="both">Ich bin noch unsicher</option></select>
          </div>
          <fieldset><legend>Wie häufig?</legend>
            <div class="frequency-grid">
              <label class="choice frequency"><input type="radio" name="frequency" value="Regelmäßig" checked><span>Regelmäßig</span></label>
              <label class="choice frequency"><input type="radio" name="frequency" value="Einmalig"><span>Einmalig</span></label>
              <label class="choice frequency"><input type="radio" name="frequency" value="Noch offen"><span>Noch offen</span></label>
            </div>
          </fieldset>
          <button type="submit" class="button primary planner-button" disabled>Anfrage mit meiner Auswahl vorbereiten <span aria-hidden="true">→</span></button>
          <noscript><p>Ohne JavaScript können Sie <a href="#kontakt">direkt eine Anfrage stellen</a>.</p></noscript>
          <p class="planner-note">Sie erhalten ein individuelles Angebot. Es wird nichts verbindlich gebucht.</p>
        </form>
      </div>
    </section>'''

def metrics_panel(metrics, esc):
    items=[]
    for m in metrics:
        value=int(m["value"])
        suffix=esc(m["suffix"])
        label=esc(m["label"])
        items.append(f'<div class="metric" style="border-color:rgba(64,110,148,.24)"><div class="metric-number" aria-hidden="true"><span class="count-up" data-count="{value}">{value}</span><span class="metric-unit">{suffix}</span></div><div class="metric-label"><span class="visually-hidden">{value}{suffix} </span>{label}</div></div>')
    return '<section class="metrics-section" aria-label="Genschel Objektservice in Zahlen" style="background:#edf5fa;border-color:#e0edf5"><div class="container"><div class="metrics-grid">'+''.join(items)+'</div></div></section>'

def homepage(button, chips, checklist, cards, faq_html, contact, services, esc, display, phone, metrics, email):
    return f'''<section class="hero hero-full hero-architecture" aria-label="Qualität überzeugt">
      <figure class="hero-backdrop">
        <picture><source media="(max-width: 700px)" srcset="/assets/gewerbereinigung-abend-mobil-v15.jpg" width="1086" height="1448">
        <img src="/assets/gewerbereinigung-abend-v15.jpg" srcset="/assets/gewerbereinigung-abend-960-v15.jpg 960w, /assets/gewerbereinigung-abend-v15.jpg 1672w" sizes="100vw" width="1672" height="941" alt="Modernes Büro- und Praxisgebäude in der Abenddämmerung mit zwei Reinigungskräften bei der Büro- und Fensterreinigung im Obergeschoss (KI-generiertes Motiv)" fetchpriority="high"></picture>
      </figure>
      <div class="hero-scrim" aria-hidden="true"></div>
      <div class="container hero-inner hero-architecture-inner">
        <div class="hero-architecture-bottom">
          <p class="hero-slogan">Qualität überzeugt.</p>
          <div class="hero-contact" aria-label="Direkter Kontakt">
            <a href="tel:{esc(phone)}"><span aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6 19.8 19.8 0 0 1-3.1-8.6A2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7l.5 3a2 2 0 0 1-.6 2l-1.3 1.3a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2-.6l3 .5a2 2 0 0 1 2 2.3Z"/></svg></span>{esc(display)}</a>
            <a href="mailto:{esc(email)}"><span aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/></svg></span>{esc(email)}</a>
          </div>
        </div>
      </div>
    </section>
    {metrics_panel(metrics,esc)}
    <section class="section trust-section" id="vertrauen" aria-labelledby="trust-heading">
      <figure class="trust-backdrop"><img src="/assets/einsatzgebiet-v19.jpg" srcset="/assets/einsatzgebiet-v19-750.jpg 750w, /assets/einsatzgebiet-v19.jpg 1500w" sizes="100vw" width="1500" height="1000" alt="Stadtansicht inspiriert von Ulm und Neu-Ulm mit Donau und Münster (KI-generiertes Symbolbild)" loading="lazy" decoding="async"></figure>
      <div class="trust-scrim" aria-hidden="true"></div>
      <div class="container trust-grid">
        <div class="trust-copy">
          <h1 id="trust-heading">Professionelle Gebäudereinigung in Neu-Ulm und Ulm</h1>
          <p class="trust-intro">Genschel Objektservice ist Ihre Reinigungsfirma für Unternehmen, Arztpraxen und Gewerbeobjekte in Neu-Ulm, Ulm und Umgebung. Mit unserem eigenen Reinigungsteam sorgen wir für gepflegte Arbeitsplätze, saubere Geschäftsräume und ein angenehmes Umfeld für Ihre Kunden, Patienten und Mitarbeitenden.</p>
          <p class="trust-intro trust-secondary">Ob <a href="/leistungen/bueroreinigung/">Büroreinigung</a>, <a href="/leistungen/praxisreinigung/">Praxisreinigung</a>, regelmäßige <a href="/leistungen/unterhaltsreinigung/">Unterhaltsreinigung</a>, <a href="/leistungen/glasreinigung/">Glas- und Fensterreinigung</a> oder Grund- und Bauendreinigung: Wir stimmen den Leistungsumfang und die Termine auf Ihren Betrieb ab. Unser Anspruch ist Ihre Zufriedenheit – durch Sorgfalt, Verlässlichkeit und einen persönlichen Service. Auch Anfragen im Umkreis von bis zu 300 km nehmen wir nach Absprache entgegen.</p>
          <div class="trust-benefits">
            <article class="trust-benefit">
              <span class="trust-icon" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3 4.5 6v5.5c0 4.5 3.2 7.9 7.5 9.5 4.3-1.6 7.5-5 7.5-9.5V6L12 3Z"/><path d="m8.5 12 2.4 2.4 4.6-4.8"/></svg></span>
              <div><h3>Professionalität</h3><p>Sorgfältiges Arbeiten und professionelles Auftreten sind unser Anspruch.</p></div>
            </article>
            <article class="trust-benefit">
              <span class="trust-icon" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="5" width="18" height="16" rx="2"/><path d="M16 3v4M8 3v4M3 10h18M8 16l2.5 2.5L16 13"/></svg></span>
              <div><h3>Verlässliche Termine</h3><p>Wir planen die Reinigung passend zu Ihren Betriebsabläufen.</p></div>
            </article>
            <article class="trust-benefit">
              <span class="trust-icon" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8zM14 2v6h6M8 13h8M8 17h6"/></svg></span>
              <div><h3>Transparente Angebote</h3><p>Leistungsumfang und Kosten werden vorab klar abgestimmt.</p></div>
            </article>
            <article class="trust-benefit">
              <span class="trust-icon" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M21 11.5a8.6 8.6 0 0 1-.9 3.8 8.7 8.7 0 0 1-7.8 4.7 9 9 0 0 1-4-.9L3 21l1.9-5.3a8.7 8.7 0 0 1-.9-4A8.7 8.7 0 0 1 8.7 4a9 9 0 0 1 3.8-1H13a8.7 8.7 0 0 1 8 8z"/><path d="M8 11.5h8"/></svg></span>
              <div><h3>Persönlicher Kontakt</h3><p>Ein direkter Ansprechpartner für Ihre Fragen und Wünsche.</p></div>
            </article>
          </div>
        </div>
      </div>
    </section>
    <section class="section premium-services" id="leistungen"><div class="container"><div class="section-heading service-heading"><div><h2>Unsere Reinigungsleistungen</h2><p>Für Büros, Gewerbeobjekte und Hausverwaltungen – einmalig oder regelmäßig. Ergänzend bieten wir Haushaltsreinigung für Senioren an.</p></div><a href="#kontakt" class="text-link">Individuelles Angebot anfragen <span aria-hidden="true">→</span></a></div><div class="premium-service-list">{cards}</div><div class="gallery-foot"><a class="text-link" href="/leistungen/gebaeudereinigung/">Gebäudereinigung im Überblick <span aria-hidden="true">→</span></a></div></div></section>
    <section class="section faq-section" aria-labelledby="faq-heading"><div class="container"><div class="section-heading center"><h2 id="faq-heading">Häufig gestellte Fragen</h2></div><div class="faq">{faq_html}</div></div></section>{contact()}'''
