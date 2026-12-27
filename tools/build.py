#!/usr/bin/env python3
"""Generates a lightweight, static, German-language business site."""
import html, json, pathlib, re, struct, zlib
from services import SERVICES
ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / "public"
CFG = json.loads((ROOT / "site.json").read_text())
NAME = CFG["name"]
CITY = CFG["city"]
EMAIL = CFG["email"]
PHONE = CFG["phone_international"]
DISPLAY = CFG["phone_display"]
BASE = CFG["production_url"].rstrip("/")
LIVE = bool(CFG["publish_ready"] and CFG["legal_approved"] and BASE)
if LIVE and not all((ROOT / "legal" / filename).is_file() for filename in ("impressum.html", "datenschutz.html")):
    raise SystemExit("Vor Freigabe müssen die finalen geprüften Inhalte in legal/impressum.html und legal/datenschutz.html vorliegen.")
if CFG["publish_ready"] and not LIVE:
    raise SystemExit("Freigabe erfordert freigeprüfte Rechtstexte und eine bestätigte production_url.")
if BASE and not re.fullmatch(r"https://[A-Za-z0-9.-]+", BASE):
    raise SystemExit("production_url muss eine bestätigte HTTPS-Domain ohne Pfad sein")
def E(x): return html.escape(str(x),quote=True)
def J(x): return json.dumps(x,ensure_ascii=False).replace("</","<\\/")
def page_link(s):return "/leistungen/"+s["slug"]+"/"
def brand():
    return '<a class="brand" href="/" aria-label="Genschel Objektservice – Startseite"><span class="brand-mark" aria-hidden="true"></span><span class="brand-text">Genschel<small>Objektservice</small></span></a>'
def button(label="Angebot anfragen", href="/#kontakt", mode="primary"):
    return f'<a class="button {mode}" href="{E(href)}">{E(label)} <span aria-hidden="true" class="arrow">→</span></a>'
def header():
    return f'<a class="skip" href="#main">Zum Inhalt</a><header class="site-header"><div class="container header-inner">{brand()}<button class="menu-button" aria-expanded="false" aria-controls="main-nav">Menü</button><nav class="nav" id="main-nav" aria-label="Hauptnavigation"><a href="/#leistungen">Leistungen</a><a href="/#gewerbe">Gewerbe</a><a href="/leistungen/seniorenreinigung/">Senioren</a><a href="/#einsatzgebiet">Einsatzgebiet</a><a href="/#kontakt">Kontakt</a></nav>{button()}</div></header>'
def footer():
    links="".join(f'<a href="{page_link(s)}">{E(s["title"])}</a>' for s in SERVICES)
    return f'<footer class="footer"><div class="container"><div class="footer-grid"><div>{brand()}<p>Reinigung für Unternehmen und Senioren in Neu-Ulm und im Umkreis von bis zu 300 km.</p><div class="footer-links"><a href="tel:{E(PHONE)}">{E(DISPLAY)}</a><a href="mailto:{E(EMAIL)}">{E(EMAIL)}</a></div></div><div><h3>Leistungen</h3><div class="footer-links">{links}</div></div><div><h3>Kontakt &amp; Informationen</h3><div class="footer-links"><span>{E(CFG["street"])}<br>{E(CFG["postal_code"])} {E(CITY)}</span><a href="/#kontakt">Kontakt</a><a href="/impressum/">Impressum</a><a href="/datenschutz/">Datenschutz</a></div></div></div><div class="footer-bottom"><span>© {E(NAME)}</span><span>Bildmaterial: KI-generierte Symbolbilder</span></div></div></footer>'
def schema(s=None):
    if not LIVE:return ""
    business={"@context":"https://schema.org","@type":"LocalBusiness","@id":BASE+"/#unternehmen","name":NAME,
              "url":BASE+"/","image":BASE+"/assets/reinigung-gewerbe.jpg","telephone":PHONE,"email":EMAIL,
              "address":{"@type":"PostalAddress","streetAddress":CFG["street"],"postalCode":CFG["postal_code"],"addressLocality":CITY,"addressCountry":"DE"},
              "areaServed":{"@type":"AdministrativeArea","name":"Neu-Ulm und Umgebung (bis zu 300 km)"},
              "description":"Reinigungsdienstleistungen für Gewerbe und Senioren in Neu-Ulm und Umgebung."}
    data=business if s is None else [{"@context":"https://schema.org","@type":"Service","name":s["title"],"description":s["intro"],"url":BASE+page_link(s),"provider":{"@id":BASE+"/#unternehmen"},"areaServed":{"@type":"AdministrativeArea","name":"Neu-Ulm und Umgebung (bis zu 300 km)"}},business,
            {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Startseite","item":BASE+"/"},{"@type":"ListItem","position":2,"name":s["title"],"item":BASE+page_link(s)}]}]
    return f'<script type="application/ld+json">{J(data)}</script>'
def make_page(title,description,path,body,s=None,legal=False):
    indexable = LIVE and not legal and path!="/404.html"
    canonical=f'<link rel="canonical" href="{E(BASE+path)}"><meta property="og:url" content="{E(BASE+path)}"><meta property="og:image" content="{E(BASE+"/assets/reinigung-gewerbe.jpg")}">' if LIVE and path!="/404.html" else ""
    head=f'''<!doctype html>
<html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{E(title)}</title>
<meta name="description" content="{E(description)}"><meta name="robots" content="{"index,follow,max-image-preview:large" if indexable else "noindex,follow"}"><meta name="theme-color" content="#086f63">
<meta property="og:type" content="website"><meta property="og:locale" content="de_DE"><meta property="og:site_name" content="{E(NAME)}"><meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(description)}">
{canonical}<link rel="icon" type="image/png" href="/assets/favicon.png"><link rel="stylesheet" href="/assets/styles.css">{schema(s) if not legal else ""}
<script defer src="/assets/site.js"></script></head><body>{header()}<main id="main">{body}</main>{footer()}</body></html>'''
    filename=OUT/(path.lstrip("/") if path.endswith(".html") else path.strip("/")+"/index.html" if path!="/" else "index.html")
    filename.parent.mkdir(parents=True,exist_ok=True)
    filename.write_text(head,encoding="utf-8")
def chips(items):
    return '<div class="industries">'+"".join(f'<span class="industry-chip">{E(x)}</span>' for x in items)+"</div>"
def checklist(items):
    return '<ul class="bullet-list">'+"".join(f'<li>{E(x)}</li>' for x in items)+"</ul>"
def crumb(label):
    return f'<nav class="breadcrumb" aria-label="Brotkrumennavigation"><a href="/">Startseite</a><span aria-hidden="true">/</span><span aria-current="page">{E(label)}</span></nav>'
def contact(default=None):
    options="".join(f'<option value="{E(s["title"])}"{" selected" if default==s["title"] else ""}>{E(s["title"])}</option>' for s in SERVICES)
    return f'''<section class="contact-section" id="kontakt"><div class="container contact-grid"><div><div class="eyebrow">Kontakt</div><h2>Ihre Reinigung beginnt mit einer Anfrage.</h2><p>Beschreiben Sie kurz, welche Reinigung Sie benötigen. Wir klären den Umfang und erstellen Ihnen ein individuelles Angebot.</p><div class="contact-links"><a class="contact-link" href="tel:{E(PHONE)}"><small>Telefon</small>{E(DISPLAY)}</a><a class="contact-link" href="mailto:{E(EMAIL)}"><small>E-Mail</small>{E(EMAIL)}</a><span class="contact-link"><small>Standort</small>Neu-Ulm</span></div></div><form class="contact-form" id="request-form" data-email="{E(EMAIL)}"><h3>Anfrage vorbereiten</h3><div class="form-row"><div class="field"><label for="request-name">Name / Unternehmen *</label><input id="request-name" name="Name" autocomplete="name" required></div><div class="field"><label for="request-town">PLZ / Ort *</label><input id="request-town" name="Ort" autocomplete="address-level2" required></div></div><div class="form-row"><div class="field"><label for="request-email">E-Mail *</label><input id="request-email" name="E-Mail" type="email" autocomplete="email" required></div><div class="field"><label for="request-phone">Telefon</label><input id="request-phone" name="Telefon" type="tel" autocomplete="tel"></div></div><div class="field"><label for="request-service">Gewünschte Leistung *</label><select id="request-service" name="Leistung" required><option value="">Bitte auswählen</option>{options}<option>Sonstige Anfrage</option></select></div><div class="field"><label for="request-message">Weitere Angaben</label><textarea id="request-message" name="Nachricht" placeholder="z. B. Objektfläche, Häufigkeit, gewünschter Starttermin"></textarea></div><button class="button primary" type="submit" disabled>E-Mail vorbereiten <span class="arrow" aria-hidden="true">→</span></button><p class="small">Die Angaben werden in Ihrem E-Mail-Programm geöffnet. Sie entscheiden selbst, ob Sie diese absenden. <a href="/datenschutz/">Datenschutz</a></p><p class="form-status" id="form-status" aria-live="polite"></p><noscript><p>Bitte schreiben Sie uns direkt an <a href="mailto:{E(EMAIL)}">{E(EMAIL)}</a>.</p></noscript></form></div></section>'''
icons={"u":"◷","g":"▦","f":"⊞","i":"✳","b":"⌂","s":"♡"}
cards="".join(f'<article class="service-card"><div class="service-icon" aria-hidden="true">{icons[s["icon"]]}</div><h3>{E(s["title"])}</h3><p>{E(s["short"])}</p><a class="text-link" href="{page_link(s)}">Leistung ansehen <span aria-hidden="true">→</span><span class="visually-hidden">: {E(s["title"])}</span></a></article>' for s in SERVICES)
faq=[
    ("In welchem Gebiet bieten Sie Reinigungen an?","Unser Standort ist Neu-Ulm. Wir nehmen Anfragen aus einem Umkreis von bis zu 300 km entgegen. Ob und wann wir Ihren Standort bedienen können, klären wir individuell."),
    ("Kann ich eine regelmäßige oder nur einmalige Reinigung buchen?","Beides ist möglich. Der gewünschte Umfang, die Reinigungsintervalle und die Termine werden vorab mit Ihnen abgestimmt."),
    ("Für welche Kunden ist Genschel Objektservice tätig?","Das Angebot richtet sich an Gewerbetreibende, Unternehmen, Hausverwaltungen, öffentliche Einrichtungen sowie Senioren, die Unterstützung bei der Haushaltsreinigung benötigen."),
    ("Wie erhalte ich ein Angebot?","Kontaktieren Sie uns telefonisch oder per E-Mail und teilen Sie uns die gewünschte Leistung, den Standort und möglichst die Objektgröße mit. Auf dieser Grundlage klären wir Ihren Bedarf."),
    ("Übernehmen Sie auch Spezialreinigungen?","Nein. Wir konzentrieren uns auf allgemeine Gebäude-, Gewerbe- und Haushaltsreinigung. Spezialverfahren, Gefahrstoffreinigung und Sanierungsarbeiten gehören nicht zu unserem Angebot."),
]
faq_html="".join(f'<details><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q,a in faq)
home=f'''<section class="hero"><div class="container"><div class="hero-grid"><div><div class="eyebrow">Reinigungsunternehmen in Neu-Ulm</div><h1>Professionelle Reinigung.<br><span>Einfach sauber.</span></h1><p class="intro">Genschel Objektservice – Reinigung für Unternehmen und Senioren in Neu-Ulm und im Umkreis von bis zu 300 km. Regelmäßig oder nach individuellem Bedarf.</p><div class="actions">{button()}{button("Unsere Leistungen","#leistungen","secondary")}</div></div><div class="hero-image"><img src="/assets/reinigung-gewerbe.jpg" width="1500" height="844" alt="Professionelle Reinigung in einem hellen Bürogebäude (Symbolbild)" fetchpriority="high"><div class="image-note">Gewerbe- und Gebäudereinigung</div></div></div><div class="value-row"><div class="value"><span class="check" aria-hidden="true">✓</span>Einmalige und regelmäßige Reinigung</div><div class="value"><span class="check" aria-hidden="true">✓</span>Individuell abgestimmter Leistungsumfang</div><div class="value"><span class="check" aria-hidden="true">✓</span>Persönlicher Ansprechpartner</div></div></div></section>
<section class="section" id="leistungen"><div class="container"><div class="section-heading"><h2>Unsere Reinigungsleistungen</h2><p>Sechs Leistungsbereiche für saubere Geschäftsflächen, gepflegte Immobilien und ein angenehmes Zuhause.</p></div><div class="services-grid">{cards}</div></div></section>
<section class="section section-muted" id="gewerbe"><div class="container audience-grid"><div class="audience-copy"><div class="eyebrow">Für Unternehmen</div><h2>Gepflegte Räume für Ihren Betrieb.</h2><p>Ob Sie eine regelmäßige Reinigung Ihrer Büroräume oder die Endreinigung eines Gewerbeobjekts benötigen: Wir stimmen unsere Leistungen auf die Nutzung Ihres Objekts ab.</p>{chips(["Büros & Kanzleien","Praxen","Einzelhandel","Hausverwaltungen","Fitnessstudios","Gastronomie","Autohäuser","Lagerflächen","Öffentliche Einrichtungen"])}<div class="actions">{button("Gewerbliche Reinigung anfragen")}</div></div><div class="side-panel"><h3>Ein Ansprechpartner für Ihr Objekt</h3>{checklist(["Unterhaltsreinigung im vereinbarten Intervall","Objektbezogene Reinigungsleistungen","Einmalige Grund- und Endreinigungen","Abstimmung von Fläche, Umfang und Terminen"])}<a class="text-link" href="/leistungen/gebaeudereinigung/">Gebäudereinigung entdecken <span aria-hidden="true">→</span></a></div></div></section>
<section class="section" id="senioren"><div class="container audience-grid"><div class="audience-image"><img src="/assets/reinigung-senioren.jpg" width="1200" height="900" alt="Reinigungskraft bei einer Küchenreinigung in einem Seniorenhaushalt (Symbolbild)" loading="lazy"></div><div class="audience-copy"><div class="eyebrow">Für Senioren</div><h2>Ein sauberes Zuhause. Mehr Entlastung im Alltag.</h2><p>Wir unterstützen Seniorinnen und Senioren bei der Reinigung der eigenen Wohnung – mit Rücksicht auf persönliche Wünsche und Gewohnheiten.</p>{checklist(["Regelmäßige Wohnungsreinigung","Küche, Bad, Böden und Oberflächen","Einmalige oder wiederkehrende Termine"])}<div class="actions">{button("Reinigung für Senioren","/leistungen/seniorenreinigung/")}</div></div></div></section>
<section class="region-band" id="einsatzgebiet"><div class="container region-inner"><div><h2>Aus Neu-Ulm. In der Region für Sie da.</h2><p>Wir haben unseren Standort in Neu-Ulm und bearbeiten Reinigungsanfragen aus einem Umkreis von bis zu 300 km. Die Verfügbarkeit am jeweiligen Einsatzort klären wir mit Ihnen.</p></div>{button("Einsatzort anfragen")}</div></section>
<section class="section"><div class="container"><div class="section-heading center"><h2>So funktioniert die Zusammenarbeit</h2></div><div class="steps"><article class="step"><div class="step-label">Schritt 1</div><h3>Anfrage stellen</h3><p>Nennen Sie uns die gewünschte Leistung, den Objektstandort und Ihren Bedarf.</p></article><article class="step"><div class="step-label">Schritt 2</div><h3>Details abstimmen</h3><p>Wir klären Flächen, Reinigungsumfang, Intervalle und Termine gemeinsam mit Ihnen.</p></article><article class="step"><div class="step-label">Schritt 3</div><h3>Angebot erhalten</h3><p>Sie erhalten ein auf Ihre Anforderungen zugeschnittenes Angebot.</p></article></div></div></section>
<section class="section section-muted"><div class="container"><div class="section-heading center"><h2>Häufig gestellte Fragen</h2></div><div class="faq">{faq_html}</div></div></section>{contact()}'''
make_page("Gebäudereinigung Neu-Ulm | Genschel Objektservice","Professionelle Gebäudereinigung in Neu-Ulm und Umgebung: Unterhalts-, Glas-, Grund- und Bauendreinigung sowie Haushaltsreinigung für Senioren. Jetzt anfragen.","/",home)
for s in SERVICES:
    related="".join(f'<a href="{page_link(x)}">{E(x["title"])}<span aria-hidden="true">→</span></a>' for x in SERVICES if x!=s)
    photo = '<div class="audience-image" style="margin-top:24px"><img src="/assets/reinigung-senioren.jpg" width="1200" height="900" alt="Symbolbild zur Haushaltsreinigung für Senioren" loading="lazy"></div>' if s["slug"]=="seniorenreinigung" else ""
    body=f'''<section class="subhero"><div class="container">{crumb(s["title"])}<div class="eyebrow">{E(s["tag"])} in Neu-Ulm und Umgebung</div><h1>{E(s["seo"])} in Neu-Ulm</h1><p>{E(s["intro"])}</p><div class="actions">{button("Angebot anfragen","#kontakt")}{button("Telefonisch anfragen","tel:"+PHONE,"secondary")}</div></div></section>
<section class="section"><div class="container service-detail"><div><h2>Unsere Leistungen im Überblick</h2>{checklist(s["tasks"])}<p>{E(s["detail"])}</p></div><aside class="side-panel"><h3>Geeignet für</h3>{chips(s["clients"])}{photo}<div class="notice"><strong>Einsatzgebiet</strong><br>Neu-Ulm und Anfragen aus einem Umkreis von bis zu 300 km.</div></aside></div></section>
<section class="section section-muted"><div class="container"><div class="section-heading"><h2>Weitere Reinigungsleistungen</h2></div><div class="service-links">{related}</div></div></section>{contact(s["title"])}'''
    make_page(f'{s["seo"]} Neu-Ulm | Genschel Objektservice',s["short"]+" In Neu-Ulm und bis zu 300 km Umgebung nach Absprache. Individuelles Angebot anfragen.",page_link(s),body,s=s)
imprint=f'''<div class="container legal">{crumb("Impressum")}<h1>Impressum</h1>{"" if LIVE else '<div class="draft-notice">Entwurf: vor Veröffentlichung rechtlich prüfen und gegebenenfalls ergänzen.</div>'}<h2>Angaben zum Anbieter</h2><p>{E(NAME)}<br>Inhaber: {E(CFG["owner"])}<br>{E(CFG["street"])}<br>{E(CFG["postal_code"])} {E(CITY)}<br>Deutschland</p><h2>Kontakt</h2><p>Telefon: <a href="tel:{E(PHONE)}">{E(DISPLAY)}</a><br>E-Mail: <a href="mailto:{E(EMAIL)}">{E(EMAIL)}</a></p>{f'<h2>Umsatzsteuer-Identifikationsnummer</h2><p>{E(CFG["vat_id"])}</p>' if CFG["vat_id"] else ""}</div>'''
if LIVE: imprint='<div class="container legal">'+crumb("Impressum")+(ROOT/"legal"/"impressum.html").read_text()+'</div>'
make_page("Impressum | Genschel Objektservice","Anbieterinformationen und Kontakt von Genschel Objektservice in Neu-Ulm.","/impressum/",imprint,legal=True)
privacy=f'''<div class="container legal">{crumb("Datenschutz")}<h1>Datenschutzhinweise</h1>{"" if LIVE else '<div class="draft-notice">Entwurf: tatsächliche Hosting-Konfiguration, Verträge, Speicherdauer und alle Pflichtinformationen vor Veröffentlichung rechtlich prüfen.</div>'}
<h2>1. Verantwortlicher</h2><p>{E(NAME)}<br>{E(CFG["owner"])}<br>{E(CFG["street"])}<br>{E(CFG["postal_code"])} {E(CITY)}<br>E-Mail: <a href="mailto:{E(EMAIL)}">{E(EMAIL)}</a><br>Telefon: <a href="tel:{E(PHONE)}">{E(DISPLAY)}</a></p>
<h2>2. Bereitstellung der Website</h2><p>Die Website ist für ein statisches Hosting über Cloudflare Pages vorgesehen. Beim Abruf der Website können technisch erforderliche Zugriffsdaten, insbesondere IP-Adresse, Zeitpunkt, angeforderte Inhalte und Browserinformationen, durch den Hosting-Anbieter verarbeitet werden. Die Verarbeitung dient der Bereitstellung und Sicherheit der Website. Angaben zum eingesetzten Anbieter, möglichen Übermittlungen, Vertragsgrundlagen und Löschfristen müssen anhand der tatsächlichen Konfiguration abschließend ergänzt werden.</p>
<h2>3. Kontaktaufnahme</h2><p>Wenn Sie uns per E-Mail oder telefonisch kontaktieren, verarbeiten wir die mitgeteilten Daten zur Bearbeitung Ihrer Anfrage und gegebenenfalls zur Anbahnung eines Vertrags. Dazu können Ihr Name, Ihre Kontaktdaten und Angaben zum gewünschten Reinigungsauftrag gehören. Die Verarbeitung stützt sich je nach Anliegen auf Art. 6 Abs. 1 lit. b oder lit. f DSGVO. Anfragen werden nur so lange aufbewahrt, wie dies für die Bearbeitung, weitere berechtigte Zwecke oder gesetzliche Pflichten erforderlich ist.</p>
<h2>4. Anfrageformular</h2><p>Das Formular dieser Website erstellt lokal im Browser eine vorbereitete E-Mail. Die Website selbst übermittelt keine Formulardaten an einen Formularserver. Erst wenn Sie die Nachricht über Ihr E-Mail-Programm absenden, erhalten wir die Angaben.</p>
<h2>5. Cookies und Analyse</h2><p>Der vorliegende Website-Quellcode enthält keine eingebundenen Tracking- oder Analyse-Dienste und setzt keine eigenen Cookies. Die tatsächlichen Einstellungen des Hosting-Anbieters sind vor Veröffentlichung zu überprüfen.</p>
<h2>6. Ihre Rechte</h2><p>Nach Maßgabe der gesetzlichen Voraussetzungen haben Sie insbesondere Rechte auf Auskunft, Berichtigung, Löschung, Einschränkung der Verarbeitung, Datenübertragbarkeit und Widerspruch. Sie können sich bei einer Datenschutzaufsichtsbehörde beschweren. Soweit eine Verarbeitung auf Ihrer Einwilligung beruht, können Sie diese für die Zukunft widerrufen.</p>
</div>'''
if LIVE: privacy='<div class="container legal">'+crumb("Datenschutz")+(ROOT/"legal"/"datenschutz.html").read_text()+'</div>'
make_page("Datenschutz | Genschel Objektservice","Datenschutzhinweise für die Website von Genschel Objektservice.","/datenschutz/",privacy,legal=True)
make_page("Seite nicht gefunden | Genschel Objektservice","Die aufgerufene Seite wurde nicht gefunden.","/404.html",f'<section class="section"><div class="container"><h1>Seite nicht gefunden</h1><p style="margin-top:16px">Hier geht es zurück zu unseren Reinigungsleistungen.</p><div class="actions">{button("Zur Startseite","/")}</div></div></section>',legal=True)
# Keep robots permissive so search engines can see the page-level noindex during preview.
(OUT/"robots.txt").write_text("User-agent: *\nAllow: /\n"+(f"Sitemap: {BASE}/sitemap.xml\n" if LIVE else "# Entwurf: noindex in allen HTML-Seiten; Sitemap folgt bei Freigabe.\n"))
paths=["/"]+[page_link(s) for s in SERVICES]
if LIVE:
    xml='<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+"".join(f"  <url><loc>{E(BASE+p)}</loc></url>\n" for p in paths)+"</urlset>\n"
    (OUT/"sitemap.xml").write_text(xml)
elif (OUT/"sitemap.xml").exists():
    (OUT/"sitemap.xml").unlink()
(OUT/"_headers").write_text("/*\n  X-Content-Type-Options: nosniff\n  Referrer-Policy: strict-origin-when-cross-origin\n  X-Frame-Options: SAMEORIGIN\n  Permissions-Policy: camera=(), microphone=(), geolocation=()\n"+("" if LIVE else "  X-Robots-Tag: noindex, follow\n")+"/assets/*\n  Cache-Control: public, max-age=86400\n")
# Small raster favicon consisting of the brand color and a simple G-shaped white mark.
def png_chunk(t,d):return struct.pack(">I",len(d))+t+d+struct.pack(">I",zlib.crc32(t+d)&0xffffffff)
rows=[]
for y in range(64):
    row=bytearray()
    for x in range(64):
        r=((x-31.5)**2+(y-31.5)**2)**.5
        col=(8,111,99)
        if 19<r<24 and not (x>34 and y<29) or 32<=x<=52 and 29<=y<=35 or 46<=x<=52 and 29<=y<=46:col=(255,255,255)
        row.extend(col)
    rows.append(b"\x00"+row)
(OUT/"assets"/"favicon.png").write_bytes(b"\x89PNG\r\n\x1a\n"+png_chunk(b"IHDR",struct.pack(">IIBBBBB",64,64,8,2,0,0,0))+png_chunk(b"IDAT",zlib.compress(b"".join(rows)))+png_chunk(b"IEND",b""))
print(f"Generated {len(paths)+3} HTML pages; production={'yes' if LIVE else 'noindex-preview'}")
