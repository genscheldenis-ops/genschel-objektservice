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
        items.append(f'<div class="metric"><div class="metric-number" aria-hidden="true"><span class="count-up" data-count="{value}">{value}</span><span class="metric-unit">{suffix}</span></div><div class="metric-label"><span class="visually-hidden">{value}{suffix} </span>{label}</div></div>')
    return '<section class="metrics-section" aria-label="Genschel Objektservice in Zahlen"><div class="container"><div class="metrics-grid">'+''.join(items)+'</div></div></section>'

def homepage(button, chips, checklist, cards, faq_html, contact, services, esc, display, phone, metrics):
    return f'''<section class="hero hero-full">
      <figure class="hero-backdrop"><img src="/assets/hero-reinigungskraft-v5.jpg" srcset="/assets/hero-reinigungskraft-720.jpg 720w, /assets/hero-reinigungskraft-1280.jpg 1280w, /assets/hero-reinigungskraft-v5.jpg 1672w" sizes="100vw" width="1672" height="941" alt="Reinigungskraft wischt mit einem blauen Mikrofasertuch eine Arbeitsfläche im Büro (Symbolbild)" fetchpriority="high"></figure>
      <div class="hero-scrim" aria-hidden="true"></div>
      <div class="container hero-inner"><div class="hero-grid">
      <div class="hero-copy"><div class="eyebrow">Gebäudereinigung in Neu-Ulm &amp; Ulm</div>
        <h1>Professionelle<br class="desktop-break"> Reinigung für<br class="desktop-break"> <span>Unternehmen.</span></h1>
        <p class="intro">Genschel Objektservice ist auf die Reinigung von Büros, Gewerbeobjekten und Unternehmen in Neu-Ulm, Ulm und Umgebung spezialisiert. Ergänzend reinigen wir Seniorenhaushalte.</p>
        <div class="actions">{button("Gewerbereinigung planen","#reinigungsplaner")}{button("Leistungen ansehen","#leistungen","secondary")}</div>
        <a class="hero-phone" href="tel:{esc(phone)}">Lieber persönlich? <strong>{esc(display)}</strong></a>
      </div>
    </div><div class="value-row"><div class="value"><span class="check" aria-hidden="true">✓</span>Einmalig und regelmäßig</div><div class="value"><span class="check" aria-hidden="true">✓</span>Individuell abgestimmte Leistungen</div><div class="value"><span class="check" aria-hidden="true">✓</span>Persönlicher Ansprechpartner</div></div></div>
    <span class="hero-image-label">Symbolbild</span></section>
    {metrics_panel(metrics,esc)}
    <section class="section service-gallery" id="leistungen"><div class="container"><div class="section-heading service-heading"><div><h2>Unsere Reinigungsleistungen</h2><p>Für Büros, Gewerbeobjekte und Hausverwaltungen – einmalig oder regelmäßig. Ergänzend bieten wir Haushaltsreinigung für Senioren an.</p></div><a href="#kontakt" class="text-link">Individuelles Angebot anfragen <span aria-hidden="true">→</span></a></div><div class="services-grid">{cards}</div><div class="gallery-foot"><a class="text-link" href="/leistungen/gebaeudereinigung/">Gebäudereinigung im Überblick <span aria-hidden="true">→</span></a><span>Die Fotos sind Symbolbilder.</span></div></div></section>
    {planner(services,esc)}
    <section class="section" id="gewerbe"><div class="container audience-grid business-grid"><div class="audience-copy"><div class="eyebrow">Für Unternehmen</div><h2>Ein gepflegter Betrieb. Jeden Arbeitstag.</h2><p>Ob Büro, Praxis, Gewerbeobjekt oder Verkaufsfläche – wir stimmen die Reinigung auf Ihren Betriebsalltag ab.</p>{chips(["Büros & Kanzleien","Praxen","Einzelhandel","Hausverwaltungen","Fitnessstudios","Gastronomie","Autohäuser","Lagerflächen","Öffentliche Einrichtungen"])}<div class="actions">{button("Gewerbliche Reinigung anfragen")}</div></div><div class="side-panel standards-panel"><h3>Reinigung nach Ihrem Bedarf</h3>{checklist(["Unterhaltsreinigung im vereinbarten Intervall","Objektbezogene Reinigungsleistungen","Einmalige Grund- und Endreinigungen","Abstimmung von Fläche, Umfang und Terminen"])}<a class="text-link" href="/leistungen/gebaeudereinigung/">Gebäudereinigung entdecken <span aria-hidden="true">→</span></a></div></div></section>
    <section class="section section-muted senior-section" id="senioren"><div class="container audience-grid"><figure class="audience-image"><img src="/assets/reinigung-senioren-v2.jpg" srcset="/assets/reinigung-senioren-640.jpg 640w, /assets/reinigung-senioren-v2.jpg 1200w" sizes="(max-width: 790px) 95vw, (max-width: 1240px) 46vw, 610px" width="1200" height="900" alt="Helles, gepflegtes Wohnzimmer (Symbolbild)" loading="lazy" decoding="async"><figcaption>Symbolbild</figcaption></figure><div class="audience-copy"><div class="eyebrow">Für Senioren</div><h2>Ein sauberes Zuhause. Mehr Zeit für sich.</h2><p>Wir unterstützen Seniorinnen und Senioren bei der Reinigung der eigenen Wohnung – mit Rücksicht auf persönliche Wünsche und Gewohnheiten.</p>{checklist(["Regelmäßige Wohnungsreinigung","Küche, Bad, Böden und Oberflächen","Einmalige oder wiederkehrende Termine"])}<div class="actions">{button("Haushaltsreinigung entdecken","/leistungen/seniorenreinigung/")}</div></div></div></section>
    <section class="region-band" id="einsatzgebiet"><div class="container region-inner"><div><div class="eyebrow">Unser Einsatzgebiet</div><h2>300 km rund um Neu-Ulm</h2><p>Wir bearbeiten Anfragen aus Neu-Ulm, Ulm und einem Umkreis von bis zu 300 km. Die Verfügbarkeit an Ihrem Standort stimmen wir individuell ab.</p></div>{button("Einsatzgebiet ansehen","/einsatzgebiet/","light")}</div></section>
    <section class="section"><div class="container"><div class="section-heading"><h2>So funktioniert die Zusammenarbeit</h2></div><div class="steps"><article class="step"><div class="step-label">01 / Anfrage</div><h3>Bedarf mitteilen</h3><p>Nennen Sie uns die gewünschte Leistung, den Objektstandort und Ihren Bedarf.</p></article><article class="step"><div class="step-label">02 / Abstimmung</div><h3>Details klären</h3><p>Wir besprechen Flächen, Reinigungsumfang, Intervalle und Termine gemeinsam mit Ihnen.</p></article><article class="step"><div class="step-label">03 / Angebot</div><h3>Angebot erhalten</h3><p>Sie erhalten ein auf Ihre Anforderungen zugeschnittenes Angebot.</p></article></div></div></section>
    <section class="section section-muted"><div class="container"><div class="section-heading center"><h2>Häufig gestellte Fragen</h2></div><div class="faq">{faq_html}</div></div></section>{contact()}'''
