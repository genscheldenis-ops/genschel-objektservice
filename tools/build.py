#!/usr/bin/env python3
"""Generates a lightweight, static, German-language business site."""
import html, json, pathlib, re, struct, zlib
from services import SERVICES, CARD_ORDER, SERVICES_BY_SLUG
from photos import page_photo, page_image
from home import homepage
from seo import SEO, HOME_TITLE, HOME_DESCRIPTION, REGION_TITLE, REGION_DESCRIPTION, make_copy, structured_data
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
    return '<a class="brand" href="/" aria-label="Genschel Objektservice – Startseite"><img src="/assets/brand-v13.png" alt="" width="192" height="192" style="width:clamp(38px,4vw,44px);height:clamp(38px,4vw,44px);flex:none" aria-hidden="true"><span class="brand-text">Genschel<small>Objektservice</small></span></a>'
def button(label="Angebot anfragen", href="/#kontakt", mode="primary"):
    return f'<a class="button {mode}" href="{E(href)}">{E(label)} <span aria-hidden="true" class="arrow">→</span></a>'
def header():
    return f'<a class="skip" href="#main">Zum Inhalt</a><header class="site-header"><div class="container header-inner">{brand()}<button class="menu-button" aria-expanded="false" aria-controls="main-nav">Menü</button><nav class="nav" id="main-nav" aria-label="Hauptnavigation"><a href="/#leistungen">Leistungen</a><a href="/leistungen/gebaeudereinigung/">Gewerbe</a><a href="/leistungen/seniorenreinigung/">Senioren</a><a href="/einsatzgebiet/">Einsatzgebiet</a><a href="/#kontakt">Kontakt</a></nav>{button()}</div></header>'
def footer():
    links="".join(f'<a href="{page_link(SERVICES_BY_SLUG[slug])}">{E(SERVICES_BY_SLUG[slug]["title"])}</a>' for slug in ("unterhaltsreinigung","gebaeudereinigung","glasreinigung","grundreinigung","bauendreinigung","seniorenreinigung"))+'<a href="/#leistungen">Alle Reinigungsleistungen →</a>'
    return f'<footer class="footer"><div class="container"><div class="footer-grid"><div>{brand()}<p>Reinigung für Unternehmen und Senioren in Neu-Ulm und im Umkreis von bis zu 300 km.</p><div class="footer-links"><a href="tel:{E(PHONE)}">{E(DISPLAY)}</a><a href="mailto:{E(EMAIL)}">{E(EMAIL)}</a></div></div><div><h3>Leistungen</h3><div class="footer-links">{links}</div></div><div><h3>Kontakt &amp; Informationen</h3><div class="footer-links"><span>{E(CFG["street"])}<br>{E(CFG["postal_code"])} {E(CITY)}</span><a href="/einsatzgebiet/">Einsatzgebiet</a><a href="/#kontakt">Kontakt</a><a href="/impressum/">Impressum</a><a href="/datenschutz/">Datenschutz</a></div></div></div><div class="footer-bottom"><span>© {E(NAME)}</span><span>Bildmaterial: KI-generierte Symbolbilder</span></div></div></footer>'
def make_page(title,description,path,body,s=None,legal=False):
    indexable = LIVE and not legal and path!="/404.html"
    if path=="/":
        social_image="/assets/gewerbereinigung-abend-v15.jpg"
        img_w,img_h=1672,941
        img_alt="Reinigung – Symbolbild"
    else:
        slug=s["slug"] if s else path.strip("/").removesuffix(".html")
        photo=page_photo(slug)
        social_image=photo["src"]
        img_w,img_h=photo["width"],photo["height"]
        img_alt=photo["alt"]+" (KI-generiertes Beispielmotiv)"
    canonical=f'<link rel="canonical" href="{E(BASE+path)}"><meta property="og:url" content="{E(BASE+path)}"><meta property="og:image" content="{E(BASE+social_image)}"><meta property="og:image:width" content="{img_w}"><meta property="og:image:height" content="{img_h}"><meta property="og:image:alt" content="{E(img_alt)}"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="{E(BASE+social_image)}">' if LIVE and path!="/404.html" else ""
    style_asset="styles-v12.css" if path=="/" else "styles.css"
    script_asset="site-v11.js" if path=="/" else "site.js"
    subpage_style='<link rel="stylesheet" href="/assets/subpages-v19.css">' if path!="/" else ""
    head=f'''<!doctype html>
<html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{E(title)}</title>
<meta name="description" content="{E(description)}"><meta name="robots" content="{"index,follow,max-image-preview:large" if indexable else "noindex,follow"}"><meta name="theme-color" content="#256bb2">
<meta property="og:type" content="website"><meta property="og:locale" content="de_DE"><meta property="og:site_name" content="{E(NAME)}"><meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(description)}">
{canonical}<link rel="icon" type="image/png" sizes="192x192" href="/assets/brand-v13.png"><link rel="stylesheet" href="/assets/{style_asset}"><link rel="stylesheet" href="/assets/styles-v18.css">{subpage_style}{structured_data(BASE,CFG,SERVICES,path,title,description,s) if LIVE and not legal else ""}
<script defer src="/assets/{script_asset}"></script></head><body{' class="home-page"' if path=="/" else ' class="subpage"'}>{header()}<main id="main">{body}</main>{footer()}</body></html>'''
    filename=OUT/(path.lstrip("/") if path.endswith(".html") else path.strip("/")+"/index.html" if path!="/" else "index.html")
    filename.parent.mkdir(parents=True,exist_ok=True)
    filename.write_text(head,encoding="utf-8")
def chips(items):
    return '<div class="industries">'+"".join(f'<span class="industry-chip">{E(x)}</span>' for x in items)+"</div>"
def checklist(items):
    return '<ul class="bullet-list">'+"".join(f'<li>{E(x)}</li>' for x in items)+"</ul>"
def crumb(label):
    return f'<nav class="breadcrumb" aria-label="Brotkrumennavigation"><a href="/">Startseite</a><span aria-hidden="true">/</span><span aria-current="page">{E(label)}</span></nav>'
def page_hero(slug, label, title, intro="", kicker="", actions="", compact=False, error=False):
    mode=" page-hero--compact" if compact else " page-hero--not-found" if error else ""
    eyebrow=f'<div class="eyebrow">{E(kicker)}</div>' if kicker else ""
    description=f'<p>{E(intro)}</p>' if intro else ""
    controls=f'<div class="actions">{actions}</div>' if actions else ""
    return f'<section class="page-hero{mode}"><div class="page-hero-content">{crumb(label)}{eyebrow}<h1>{E(title)}</h1>{description}{controls}</div><figure class="page-hero-image">{page_image(slug,E)}</figure></section>'
def legal_layout(slug, label, existing):
    # Preserve the approved text, move only the H1 into the image header.
    match=re.search(r'<h1>(.*?)</h1>',existing,re.S)
    if not match:
        raise ValueError(f"Missing legal heading for {slug}")
    content=existing[match.end():]
    return page_hero(slug,label,html.unescape(match.group(1)),compact=True)+'<div class="container legal">'+content
def contact(default=None):
    options="".join(f'<option value="{E(s["title"])}"{" selected" if default==s["title"] else ""}>{E(s["title"])}</option>' for s in SERVICES)
    return f'''<section class="contact-section" id="kontakt"><div class="container contact-grid"><div><div class="eyebrow">Kontakt</div><h2>Ihre Reinigung beginnt mit einer Anfrage.</h2><p>Beschreiben Sie kurz, welche Reinigung Sie benötigen. Wir klären den Umfang und erstellen Ihnen ein individuelles Angebot.</p><div class="contact-links"><a class="contact-link" href="tel:{E(PHONE)}"><small>Telefon</small>{E(DISPLAY)}</a><a class="contact-link" href="mailto:{E(EMAIL)}"><small>E-Mail</small>{E(EMAIL)}</a><span class="contact-link"><small>Standort</small>Neu-Ulm</span></div></div><form class="contact-form" id="request-form" data-email="{E(EMAIL)}"><h3>Anfrage vorbereiten</h3><div class="form-row"><div class="field"><label for="request-name">Name / Unternehmen *</label><input id="request-name" name="Name" autocomplete="name" required></div><div class="field"><label for="request-town">PLZ / Ort *</label><input id="request-town" name="Ort" autocomplete="address-level2" required></div></div><div class="form-row"><div class="field"><label for="request-email">E-Mail *</label><input id="request-email" name="E-Mail" type="email" autocomplete="email" required></div><div class="field"><label for="request-phone">Telefon</label><input id="request-phone" name="Telefon" type="tel" autocomplete="tel"></div></div><div class="field"><label for="request-service">Gewünschte Leistung *</label><select id="request-service" name="Leistung" required><option value="">Bitte auswählen</option>{options}<option>Sonstige Anfrage</option></select></div><div class="field"><label for="request-message">Weitere Angaben</label><textarea id="request-message" name="Nachricht" placeholder="z. B. Objektfläche, Häufigkeit, gewünschter Starttermin"></textarea></div><button class="button primary" type="submit" disabled>E-Mail vorbereiten <span class="arrow" aria-hidden="true">→</span></button><p class="small">Die Angaben werden in Ihrem E-Mail-Programm geöffnet. Sie entscheiden selbst, ob Sie diese absenden. <a href="/datenschutz/">Datenschutz</a></p><p class="form-status" id="form-status" aria-live="polite"></p><noscript><p>Bitte schreiben Sie uns direkt an <a href="mailto:{E(EMAIL)}">{E(EMAIL)}</a>.</p></noscript></form></div></section>'''
groups = [
    ("Unterhalts- & Gewerbereinigung",
     "Gepflegte Arbeitsplätze und ein einladendes Umfeld für Mitarbeitende, Kunden und Patienten. Wir reinigen Ihre Geschäftsräume regelmäßig und abgestimmt auf Ihren Betrieb.",
     "leistung-gewerbe-v16.jpg", "Gepflegtes, modernes Büro mit sauberem Boden und aufgeräumtem Besprechungsbereich",
     [("unterhaltsreinigung","Unterhaltsreinigung"),("bueroreinigung","Büroreinigung"),("praxisreinigung","Praxisreinigung"),("treppenhausreinigung","Treppenhausreinigung"),("fitnessstudioreinigung","Fitnessstudioreinigung"),("verkaufsflaechenreinigung","Verkaufsflächenreinigung")]),
    ("Glas- & Fensterreinigung",
     "Klare Sicht und ein gepflegter erster Eindruck: Wir reinigen Fenster, Rahmen, Schaufenster und geeignete Glasflächen.",
     "leistung-glas-v16.jpg", "Klare, saubere bodentiefe Fenster mit Blick auf einen begrünten Innenhof",
     [("glasreinigung","Details zur Glas- und Fensterreinigung")]),
    ("Grund-, Bau- & Objektreinigung",
     "Gründliche Reinigung bei erhöhtem Reinigungsbedarf, nach Bauarbeiten oder vor einer Übergabe – auch für Hallen und andere Gewerbeflächen.",
     "leistung-grund-v16.jpg", "Sauberer, bezugsfertiger Empfangsbereich mit gepflegtem Steinboden",
     [("grundreinigung","Grundreinigung"),("bauendreinigung","Bauendreinigung"),("teppichreinigung","Teppich- und Polsterreinigung"),("lagerreinigung","Lager- und Hallenreinigung"),("parkhausreinigung","Parkhausreinigung"),("containerreinigung","Containerreinigung"),("ferienwohnungsreinigung","Übergabereinigung")]),
    ("Haushaltsreinigung für Senioren",
     "Ein gepflegtes Zuhause, in dem Sie sich wohlfühlen können. Wir unterstützen Seniorinnen und Senioren bei der Reinigung von Böden, Küche, Bad und Wohnräumen.",
     "leistung-senioren-v16.jpg", "Sauberes, gemütliches und helles Wohnzimmer mit gepflegten Oberflächen",
     [("seniorenreinigung","Details zur Haushaltsreinigung")]),
]
def premium_service(group):
    title,description,photo,alt,links=group
    link_list="".join(f'<li><a href="{page_link(SERVICES_BY_SLUG[slug])}">{E(label)} <span aria-hidden="true">→</span></a></li>' for slug,label in links)
    return f'<article class="premium-service"><figure class="premium-service-image"><img src="/assets/{E(photo)}" alt="{E(alt)} (KI-generiertes Beispielmotiv)" width="1200" height="800" loading="lazy" decoding="async"></figure><div class="premium-service-copy"><h3>{E(title)}</h3><p>{E(description)}</p><ul class="premium-service-links">{link_list}</ul></div></article>'
cards="".join(premium_service(group) for group in groups)
faq=[
    ("In welchem Gebiet bieten Sie Reinigungen an?","Unser Standort ist Neu-Ulm. Wir nehmen Anfragen aus einem Umkreis von bis zu 300 km entgegen. Ob und wann wir Ihren Standort bedienen können, klären wir individuell."),
    ("Kann ich eine regelmäßige oder nur einmalige Reinigung buchen?","Beides ist möglich. Der gewünschte Umfang, die Reinigungsintervalle und die Termine werden vorab mit Ihnen abgestimmt."),
    ("Für welche Kunden ist Genschel Objektservice tätig?","Das Angebot richtet sich an Gewerbetreibende, Unternehmen, Hausverwaltungen, öffentliche Einrichtungen sowie Senioren, die Unterstützung bei der Haushaltsreinigung benötigen."),
    ("Wie erhalte ich ein Angebot?","Kontaktieren Sie uns telefonisch oder per E-Mail und teilen Sie uns die gewünschte Leistung, den Standort und möglichst die Objektgröße mit. Auf dieser Grundlage klären wir Ihren Bedarf."),
    ("Übernehmen Sie auch Spezialreinigungen?","Nein. Wir konzentrieren uns auf allgemeine Gebäude-, Gewerbe- und Haushaltsreinigung. Spezialverfahren, Gefahrstoffreinigung und Sanierungsarbeiten gehören nicht zu unserem Angebot."),
]
faq_html="".join(f'<details><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q,a in faq)
home=homepage(button,chips,checklist,cards,faq_html,contact,SERVICES,E,DISPLAY,PHONE,CFG["metrics"],EMAIL)
make_page(HOME_TITLE,HOME_DESCRIPTION,"/",home)
for s in SERVICES:
    related_slugs = {
        "unterhaltsreinigung":["bueroreinigung","praxisreinigung","verkaufsflaechenreinigung","fitnessstudioreinigung"],
        "gebaeudereinigung":["treppenhausreinigung","lagerreinigung","parkhausreinigung","unterhaltsreinigung"],
        "glasreinigung":["unterhaltsreinigung","bueroreinigung","verkaufsflaechenreinigung","seniorenreinigung"],
        "grundreinigung":["teppichreinigung","bauendreinigung","unterhaltsreinigung","seniorenreinigung"],
        "bauendreinigung":["containerreinigung","ferienwohnungsreinigung","grundreinigung","glasreinigung"],
        "seniorenreinigung":["glasreinigung","grundreinigung","teppichreinigung"],
        "bueroreinigung":["unterhaltsreinigung","glasreinigung","teppichreinigung","grundreinigung"],
        "praxisreinigung":["unterhaltsreinigung","glasreinigung","grundreinigung","bueroreinigung"],
        "treppenhausreinigung":["gebaeudereinigung","glasreinigung","parkhausreinigung","grundreinigung"],
        "lagerreinigung":["gebaeudereinigung","parkhausreinigung","grundreinigung","unterhaltsreinigung"],
        "fitnessstudioreinigung":["unterhaltsreinigung","grundreinigung","glasreinigung","teppichreinigung"],
        "verkaufsflaechenreinigung":["glasreinigung","unterhaltsreinigung","grundreinigung","bueroreinigung"],
        "teppichreinigung":["grundreinigung","bueroreinigung","unterhaltsreinigung","seniorenreinigung"],
        "parkhausreinigung":["gebaeudereinigung","treppenhausreinigung","lagerreinigung","grundreinigung"],
        "ferienwohnungsreinigung":["bauendreinigung","grundreinigung","glasreinigung","gebaeudereinigung"],
        "containerreinigung":["bauendreinigung","unterhaltsreinigung","lagerreinigung","bueroreinigung"],
    }[s["slug"]]
    related="".join(f'<a href="{page_link(x)}">{E(x["title"])}<span aria-hidden="true">→</span></a>' for x in (SERVICES_BY_SLUG[slug] for slug in related_slugs))
    hero=page_hero(s["slug"],s["title"],SEO[s["slug"]]["heading"],s["intro"],s["tag"]+" in Neu-Ulm und Umgebung",button("Angebot anfragen","#kontakt")+button("Telefonisch anfragen","tel:"+PHONE,"secondary"))
    body=f'''{hero}
<section class="section"><div class="container service-detail"><div><h2>Unsere Leistungen im Überblick</h2>{checklist(s["tasks"])}<p>{E(s["detail"])}</p></div><aside class="side-panel"><h3>Geeignet für</h3>{chips(s["clients"])}<div class="notice"><strong>Einsatzgebiet</strong><br>Neu-Ulm, Ulm und weitere Einsatzorte im Umkreis von bis zu 300 km nach Absprache. <a href="/einsatzgebiet/">Einsatzgebiet ansehen</a></div></aside></div></section>
{make_copy(s["slug"],E)}
<section class="section section-muted"><div class="container"><div class="section-heading service-heading"><h2>Weitere Reinigungsleistungen</h2><a class="text-link" href="/#leistungen">Alle Leistungen ansehen →</a></div><div class="service-links">{related}</div></div></section>{contact(s["title"])}'''
    make_page(SEO[s["slug"]]["title"],SEO[s["slug"]]["description"],page_link(s),body,s=s)
region_hero=page_hero("einsatzgebiet","Einsatzgebiet","Reinigungsservice in Neu-Ulm, Ulm und Umgebung","Genschel Objektservice hat seinen Sitz in Neu-Ulm. Wir nehmen Reinigungsanfragen von Unternehmen, Hausverwaltungen und Senioren aus einem Umkreis von bis zu 300 km entgegen. Ob und in welchem Umfang ein Einsatz möglich ist, besprechen wir individuell.","Gebäudereinigung aus Neu-Ulm",button("Einsatzort anfragen","#kontakt")+button("Telefonisch anfragen","tel:"+PHONE,"secondary"))
region=f'''{region_hero}
<section class="section"><div class="container"><div class="section-heading"><h2>Reinigung in der Region</h2><p>Ob wir Ihren Standort bedienen können, hängt vom Objekt, dem Termin und dem Leistungsumfang ab.</p></div><div class="seo-copy-grid">
<article class="seo-copy-block"><h3>Neu-Ulm und Landkreis Neu-Ulm</h3><p>Für Unternehmen, Immobilien, Arztpraxen und Seniorenhaushalte vereinbaren wir regelmäßige oder einmalige Reinigungsarbeiten. Nennen Sie uns Ihren konkreten Objektstandort.</p></article>
<article class="seo-copy-block"><h3>Ulm und Alb-Donau-Kreis</h3><p>Auch für Anfragen aus Ulm und der umliegenden Region können wir die passenden Reinigungsleistungen sowie die gewünschte Häufigkeit abstimmen.</p></article>
<article class="seo-copy-block"><h3>Weitere Einsatzorte nach Absprache</h3><p>Für größere oder einmalige Reinigungsaufträge prüfen wir auch Anfragen aus einem weiteren Umkreis von bis zu 300 km. Verfügbarkeit und Anfahrt hängen vom Auftrag ab.</p></article></div></div></section>
<section class="section section-muted"><div class="container"><div class="section-heading"><h2>Unsere Leistungen in der Region</h2></div><div class="service-links">{"".join(f'<a href="{page_link(x)}">{E(x["title"])}<span aria-hidden="true">→</span></a>' for x in SERVICES)}</div></div></section>{contact()}'''
make_page(REGION_TITLE,REGION_DESCRIPTION,"/einsatzgebiet/",region)
imprint=f'''<div class="container legal">{crumb("Impressum")}<h1>Impressum</h1>{"" if LIVE else '<div class="draft-notice">Entwurf: vor Veröffentlichung rechtlich prüfen und gegebenenfalls ergänzen.</div>'}<h2>Angaben zum Anbieter</h2><p>{E(NAME)}<br>Inhaber: {E(CFG["owner"])}<br>{E(CFG["street"])}<br>{E(CFG["postal_code"])} {E(CITY)}<br>Deutschland</p><h2>Kontakt</h2><p>Telefon: <a href="tel:{E(PHONE)}">{E(DISPLAY)}</a><br>E-Mail: <a href="mailto:{E(EMAIL)}">{E(EMAIL)}</a></p>{f'<h2>Umsatzsteuer-Identifikationsnummer</h2><p>{E(CFG["vat_id"])}</p>' if CFG["vat_id"] else ""}</div>'''
if LIVE: imprint='<div class="container legal">'+crumb("Impressum")+(ROOT/"legal"/"impressum.html").read_text()+'</div>'
make_page("Impressum | Genschel Objektservice","Anbieterinformationen und Kontakt von Genschel Objektservice in Neu-Ulm.","/impressum/",legal_layout("impressum","Impressum",imprint),legal=True)
privacy=f'''<div class="container legal">{crumb("Datenschutz")}<h1>Datenschutzhinweise</h1>{"" if LIVE else '<div class="draft-notice">Entwurf: tatsächliche Hosting-Konfiguration, Verträge, Speicherdauer und alle Pflichtinformationen vor Veröffentlichung rechtlich prüfen.</div>'}
<h2>1. Verantwortlicher</h2><p>{E(NAME)}<br>{E(CFG["owner"])}<br>{E(CFG["street"])}<br>{E(CFG["postal_code"])} {E(CITY)}<br>E-Mail: <a href="mailto:{E(EMAIL)}">{E(EMAIL)}</a><br>Telefon: <a href="tel:{E(PHONE)}">{E(DISPLAY)}</a></p>
<h2>2. Bereitstellung der Website</h2><p>Die Website ist für ein statisches Hosting über Cloudflare Workers vorgesehen. Beim Abruf der Website können technisch erforderliche Zugriffsdaten, insbesondere IP-Adresse, Zeitpunkt, angeforderte Inhalte und Browserinformationen, durch den Hosting-Anbieter verarbeitet werden. Die Verarbeitung dient der Bereitstellung und Sicherheit der Website. Angaben zum eingesetzten Anbieter, möglichen Übermittlungen, Vertragsgrundlagen und Löschfristen müssen anhand der tatsächlichen Konfiguration abschließend ergänzt werden.</p>
<h2>3. Kontaktaufnahme</h2><p>Wenn Sie uns per E-Mail oder telefonisch kontaktieren, verarbeiten wir die mitgeteilten Daten zur Bearbeitung Ihrer Anfrage und gegebenenfalls zur Anbahnung eines Vertrags. Dazu können Ihr Name, Ihre Kontaktdaten und Angaben zum gewünschten Reinigungsauftrag gehören. Die Verarbeitung stützt sich je nach Anliegen auf Art. 6 Abs. 1 lit. b oder lit. f DSGVO. Anfragen werden nur so lange aufbewahrt, wie dies für die Bearbeitung, weitere berechtigte Zwecke oder gesetzliche Pflichten erforderlich ist.</p>
<h2>4. Anfrageformular</h2><p>Der Reinigungsplaner und das Anfrageformular verarbeiten Ihre Auswahl und Eingaben lokal im Browser. Das Anfrageformular öffnet eine vorbereitete E-Mail. Die Website selbst übermittelt keine Formulardaten an einen Formularserver. Erst wenn Sie die Nachricht über Ihr E-Mail-Programm absenden, erhalten wir die Angaben.</p>
<h2>5. Cookies und Analyse</h2><p>Der vorliegende Website-Quellcode enthält keine eingebundenen Tracking- oder Analyse-Dienste und setzt keine eigenen Cookies. Die tatsächlichen Einstellungen des Hosting-Anbieters sind vor Veröffentlichung zu überprüfen.</p>
<h2>6. Ihre Rechte</h2><p>Nach Maßgabe der gesetzlichen Voraussetzungen haben Sie insbesondere Rechte auf Auskunft, Berichtigung, Löschung, Einschränkung der Verarbeitung, Datenübertragbarkeit und Widerspruch. Sie können sich bei einer Datenschutzaufsichtsbehörde beschweren. Soweit eine Verarbeitung auf Ihrer Einwilligung beruht, können Sie diese für die Zukunft widerrufen.</p>
</div>'''
if LIVE: privacy='<div class="container legal">'+crumb("Datenschutz")+(ROOT/"legal"/"datenschutz.html").read_text()+'</div>'
make_page("Datenschutz | Genschel Objektservice","Datenschutzhinweise für die Website von Genschel Objektservice.","/datenschutz/",legal_layout("datenschutz","Datenschutz",privacy),legal=True)
make_page("Seite nicht gefunden | Genschel Objektservice","Die aufgerufene Seite wurde nicht gefunden.","/404.html",page_hero("404","Seite nicht gefunden","Seite nicht gefunden","Hier geht es zurück zu unseren Reinigungsleistungen.",actions=button("Zur Startseite","/"),error=True),legal=True)
# Keep robots permissive so search engines can see the page-level noindex during preview.
(OUT/"robots.txt").write_text("User-agent: *\nAllow: /\n"+(f"Sitemap: {BASE}/sitemap.xml\n" if LIVE else "# Entwurf: noindex in allen HTML-Seiten; Sitemap folgt bei Freigabe.\n"))
paths=["/","/einsatzgebiet/"]+[page_link(s) for s in SERVICES]
if LIVE:
    xml='<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+"".join(f"  <url><loc>{E(BASE+p)}</loc></url>\n" for p in paths)+"</urlset>\n"
    (OUT/"sitemap.xml").write_text(xml)
elif (OUT/"sitemap.xml").exists():
    (OUT/"sitemap.xml").unlink()
(OUT/"_headers").write_text("/*\n  X-Content-Type-Options: nosniff\n  Referrer-Policy: strict-origin-when-cross-origin\n  X-Frame-Options: SAMEORIGIN\n  Permissions-Policy: camera=(), microphone=(), geolocation=()\n"+("" if LIVE else "  X-Robots-Tag: noindex, follow\n")+"/assets/*\n  Cache-Control: public, max-age=86400\n")
# Original geometric brand mark: commercial buildings, light-blue facade and shine.
# Render at 192 px with supersampling; transparent corners, no third-party dependencies.
def png_chunk(t,d):
    return struct.pack(">I",len(d))+t+d+struct.pack(">I",zlib.crc32(t+d)&0xffffffff)

def inside_polygon(x,y,points):
    inside=False
    a=points[-1]
    for b in points:
        if (a[1]>y)!=(b[1]>y) and x<(b[0]-a[0])*(y-a[1])/(b[1]-a[1])+a[0]:
            inside=not inside
        a=b
    return inside

NAVY=(15,54,94,255)
WHITE=(249,253,255,255)
SKY=(132,203,251,255)
MID=(58,147,213,255)
# The paired angled blue/white facades form a crisp, modern skyline.
shapes=[
    (WHITE,[(12,49),(12,26),(31,13),(31,49)]),
    (SKY,[(31,13),(41,21),(41,49),(31,49)]),
    (MID,[(41,31),(53,25),(53,49),(41,49)]),
    (NAVY,[(17,30),(22,27),(22,33),(17,36)]),
    (NAVY,[(24,25),(28,22),(28,28),(24,31)]),
    (NAVY,[(17,40),(22,37),(22,43),(17,46)]),
    (NAVY,[(24,35),(28,32),(28,38),(24,41)]),
    (NAVY,[(35,27),(38,29),(38,35),(35,33)]),
    (NAVY,[(35,38),(38,40),(38,46),(35,44)]),
    (NAVY,[(45,34),(49,32),(49,38),(45,40)]),
    (WHITE,[(12,49),(53,49),(53,52),(12,52)]),
    (WHITE,[(49,6),(51.2,12.8),(58,15),(51.2,17.2),(49,24),(46.8,17.2),(40,15),(46.8,12.8)]),
]
def mark_sample(x,y):
    # Rounded navy field gives the mark legibility over both light and dark headers.
    if min(x,y,64-x,64-y)<1:
        return (0,0,0,0)
    dx=max(12-x, x-52, 0)
    dy=max(12-y, y-52, 0)
    if dx*dx+dy*dy>121:
        return (0,0,0,0)
    c=NAVY
    for fill,poly in shapes:
        if inside_polygon(x,y,poly):
            c=fill
    return c

size=192
rows=[]
for y in range(size):
    row=bytearray()
    for x in range(size):
        samples=[mark_sample((x+ox)*64/size,(y+oy)*64/size) for oy in (.125,.375,.625,.875) for ox in (.125,.375,.625,.875)]
        alpha=sum(c[3] for c in samples)
        if alpha:
            row.extend([round(sum(c[i]*c[3] for c in samples)/alpha) for i in range(3)]+[round(alpha/16)])
        else:
            row.extend((0,0,0,0))
    rows.append(b"\x00"+row)
mark=b"\x89PNG\r\n\x1a\n"+png_chunk(b"IHDR",struct.pack(">IIBBBBB",size,size,8,6,0,0,0))+png_chunk(b"IDAT",zlib.compress(b"".join(rows)))+png_chunk(b"IEND",b"")
(OUT/"assets"/"brand-v13.png").write_bytes(mark)
# Keep the former URL compatible, while the versioned URL bypasses stale icon caches.
(OUT/"assets"/"favicon.png").write_bytes(mark)
print(f"Generated {len(paths)+3} HTML pages; production={'yes' if LIVE else 'noindex-preview'}")
