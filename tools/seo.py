"""Meaningful on-page SEO copy and structured data for the real service area."""
import json
from html import escape
from photos import page_photo

HOME_TITLE="Gebäudereinigung Neu-Ulm & Ulm | Genschel Objektservice"
HOME_DESCRIPTION="Professionelle Gebäudereinigung in Neu-Ulm und Ulm: Büroreinigung, Praxisreinigung, Unterhaltsreinigung und Fensterreinigung für Unternehmen. Angebot anfragen."
REGION_TITLE="Einsatzgebiet Neu-Ulm & Ulm | Genschel Objektservice"
REGION_DESCRIPTION="Reinigungsservice aus Neu-Ulm: Anfragen aus Ulm, der Region und einem Umkreis von bis zu 300 km. Verfügbarkeit am Einsatzort individuell klären."
SEO={
 "unterhaltsreinigung":{
    "title":"Büro- & Unterhaltsreinigung Neu-Ulm | Genschel Objektservice",
    "description":"Regelmäßige Büro-, Praxis- und Unterhaltsreinigung für Unternehmen in Neu-Ulm und Ulm. Reinigungsumfang und Termine individuell abstimmen.",
    "heading":"Büro- und Unterhaltsreinigung in Neu-Ulm und Ulm",
    "content":[("Regelmäßige Büroreinigung", "Wir reinigen Arbeitsplätze, Besprechungsräume, Teeküchen, Sanitärbereiche und gemeinsam genutzte Flächen. Wie oft und zu welchen Zeiten die Reinigung erfolgt, wird auf Ihr Büro und den Betriebsablauf abgestimmt."),
               ("Reinigung von Praxen, Verkaufsflächen und Gewerberäumen", "Bei medizinischen Praxen klären wir vor Auftragsbeginn die Anforderungen an die allgemeine Reinigung und die geltenden Hygienevorgaben. Spezialdesinfektion und spezielle medizinische Reinigungsverfahren sind nicht Bestandteil unseres Standardangebots. Auch für Einzelhandel, Kanzleien und Fitnessstudios vereinbaren wir den Leistungsumfang objektbezogen."),
               ("Reinigungsintervall und Umfang", "Für ein Angebot benötigen wir die zu reinigenden Räume, die ungefähre Fläche, die gewünschten Reinigungsintervalle und mögliche Vorgaben zur Zugänglichkeit.")],
 },
 "gebaeudereinigung":{
    "title":"Gebäudereinigung für Hausverwaltungen Neu-Ulm | Genschel",
    "description":"Gebäude-, Treppenhaus- und Gemeinschaftsflächenreinigung in Neu-Ulm und Ulm für Hausverwaltungen und Gewerbeobjekte. Angebot anfragen.",
    "heading":"Gebäudereinigung für Gewerbe und Hausverwaltungen in Neu-Ulm und Ulm",
    "content":[("Treppenhausreinigung und Gemeinschaftsflächen", "Ein regelmäßiger Reinigungsplan für Eingänge, Treppen, Handläufe, Flure und sonstige zugängliche Gemeinschaftsflächen hilft, ein gepflegtes Erscheinungsbild für Mieter, Besucher und Mitarbeiter zu erhalten."),
               ("Objektreinigung für Hausverwaltungen und Unternehmen", "Für Immobilien, Wohnanlagen, Gewerbeflächen, Lagerbereiche und zugängliche Außenflächen werden die einzelnen Aufgaben und Reinigungsintervalle vorab vereinbart. Tätigkeiten an Maschinen und gefährliche Arbeiten gehören nicht zu unserem Standardangebot."),
               ("Was benötigen wir für Ihr Angebot?", "Hilfreich sind die Objektadresse, Anzahl der Etagen oder Treppenhäuser, Flächengröße, Bodenbeläge, gewünschte Intervalle und Angaben zu den zu reinigenden Außen- und Gemeinschaftsbereichen.")],
 },
 "glasreinigung":{
    "title":"Fenster- & Glasreinigung Neu-Ulm und Ulm | Genschel",
    "description":"Fensterreinigung, Schaufenster, Glasflächen und Rahmen für Gewerbe, Hausverwaltungen und Senioren in Neu-Ulm und Ulm. Angebot nach Absprache.",
    "heading":"Fenster- und Glasreinigung in Neu-Ulm und Ulm",
    "content":[("Fensterreinigung und Schaufenster", "Wir reinigen zugängliche Fenster, Schaufenster, Glastüren und Glastrennwände. Fensterrahmen und Fensterbänke können je nach gewünschtem Leistungsumfang berücksichtigt werden."),
               ("Glasreinigung für Unternehmen und Senioren", "Für Geschäftsräume, Büros, Praxen und Seniorenhaushalte vereinbaren wir einmalige oder regelmäßig wiederkehrende Glasreinigungen. Entscheidend sind die Erreichbarkeit, Anzahl, Größe und Beschaffenheit der Fenster."),
               ("So können wir Ihre Anfrage kalkulieren", "Geben Sie nach Möglichkeit die Anzahl und Abmessungen der Fenster, die Etage, die gewünschten Innen- und Außenseiten sowie die Reinigung von Rahmen an. Fotos helfen uns dabei, den Aufwand einzuordnen. Höhenarbeiten und Spezialverfahren bieten wir nicht als Standardleistung an.")],
 },
 "grundreinigung":{
    "title":"Grund- & Intensivreinigung Neu-Ulm | Genschel Objektservice",
    "description":"Gründliche Reinigung stark beanspruchter Böden, Küchen, Sanitärbereiche und geeigneter Oberflächen in Neu-Ulm und Ulm. Individuell anfragen.",
    "heading":"Grund- und Intensivreinigung in Neu-Ulm und Ulm",
    "content":[("Intensive Reinigung von Böden und Oberflächen", "Eine Grundreinigung kommt infrage, wenn eine laufende Reinigung für die vorhandenen Verschmutzungen nicht ausreicht. Wir beurteilen geeignete Bodenbeläge und Oberflächen vorab und vereinbaren die Reinigungsschritte."),
               ("Küchen- und Sanitärbereiche", "Wir übernehmen die gründliche Reinigung der vereinbarten zugänglichen Flächen im alltäglichen gewerblichen und privaten Umfeld für Senioren. Maschinenreinigung, Gefahrstoffe, Sanierung und Spezialdesinfektion sind nicht enthalten."),
               ("Einmalige Reinigung oder Ergänzung zur Unterhaltsreinigung", "Eine Grundreinigung kann als einzelne Maßnahme oder als Ergänzung zur regelmäßigen Unterhaltsreinigung vereinbart werden. Geben Sie uns Informationen zu Material, Fläche, Verschmutzungsgrad und gewünschtem Termin.")],
 },
 "bauendreinigung":{
    "title":"Bauendreinigung & Renovierungsreinigung Neu-Ulm | Genschel",
    "description":"Baufein-, Bauend- und Renovierungsreinigung in Neu-Ulm und Ulm für Bauunternehmen, Gewerbe und Hausverwaltungen. Für die Objektübergabe.",
    "heading":"Bauendreinigung und Renovierungsreinigung in Neu-Ulm und Ulm",
    "content":[("Baufein- und Bauendreinigung", "Nach Abschluss von Bau- oder Renovierungsmaßnahmen können zugängliche Räume von gewöhnlichen Bauverschmutzungen, Staub und Schmutzspuren gereinigt werden. Wir vereinbaren die konkreten Flächen, Fenster und Oberflächen vorab."),
               ("Reinigung vor der Objektübergabe", "Für Bauunternehmen, Handwerksbetriebe, Immobilienunternehmen und Hausverwaltungen kann die Endreinigung den nächsten Nutzungsschritt vorbereiten. Die Reinigung erfolgt nach Absprache, wenn die Arbeitsbereiche sicher zugänglich sind."),
               ("Informationen für eine Bauendreinigungsanfrage", "Nennen Sie uns die Objektgröße, den Abschlusszeitpunkt der Bauarbeiten, den gewünschten Übergabetermin, Bodenbeläge und den Zustand der Fenster. Bauschuttentsorgung, Gefahrstoffe und spezielle Sanierungsleistungen sind ausgeschlossen.")],
 },
 "seniorenreinigung":{
    "title":"Haushaltsreinigung für Senioren Neu-Ulm & Ulm | Genschel",
    "description":"Unterstützung bei der Wohnungsreinigung für Senioren in Neu-Ulm und Ulm: Böden, Küche, Bad, Fenster und Oberflächen. Regelmäßig oder einmalig.",
    "heading":"Haushaltsreinigung für Senioren in Neu-Ulm und Ulm",
    "content":[("Regelmäßige Reinigung zu Hause", "Wir unterstützen Seniorinnen und Senioren bei der Wohnungsreinigung: etwa beim Staubsaugen, Bodenwischen, Staubwischen sowie der Reinigung von Küche und Badezimmer. Die vereinbarten Aufgaben richten sich nach den persönlichen Wünschen."),
               ("Auch Angehörige können eine Anfrage stellen", "Ob Sie für sich selbst oder für einen Angehörigen Unterstützung suchen: Gemeinsam klären wir, welche Räume gereinigt werden sollen, wie oft eine Reinigung benötigt wird und welche Absprachen für den Zugang sinnvoll sind."),
               ("Reinigungsleistung statt Pflege", "Das Angebot umfasst Haushaltsreinigung, keine körperbezogene Pflege oder medizinische Betreuung. Eine Kostenübernahme durch die Pflegekasse wird nicht zugesagt. Wir besprechen Ihren individuellen Reinigungsbedarf und das Angebot vor Beginn.")],
 },
}

def make_copy(slug, esc):
    items="".join(f'<article class="seo-copy-block"><h3>{esc(title)}</h3><p>{esc(text)}</p></article>' for title,text in SEO[slug]["content"])
    return f'<section class="section seo-detail"><div class="container"><div class="section-heading"><h2>Reinigung nach Ihren Anforderungen</h2></div><div class="seo-copy-grid">{items}</div><p class="seo-region-link">Unser Standort ist Neu-Ulm. Weitere Informationen zum <a href="/einsatzgebiet/">Einsatzgebiet rund um Neu-Ulm und Ulm</a>.</p></div></section>'

def structured_data(base, cfg, services, page, title, description, service=None):
    if not base:
        return ""
    bizid=base+"/#unternehmen"
    websiteid=base+"/#website"
    areas=[{"@type":"City","name":"Neu-Ulm"},{"@type":"City","name":"Ulm"},"Neu-Ulm und Umgebung; Anfragen aus einem Umkreis von bis zu 300 km nach Absprache"]
    org={"@type":"LocalBusiness","@id":bizid,"name":cfg["name"],"url":base+"/",
         "logo":{"@type":"ImageObject","url":base+"/assets/brand-v13.png","contentUrl":base+"/assets/brand-v13.png","width":192,"height":192},
         "image":[base+"/assets/gewerbereinigung-abend-v15.jpg",base+"/assets/reinigung-gewerbe-v2.jpg",base+"/assets/reinigung-senioren-v2.jpg"],
         "telephone":cfg["phone_international"],"email":cfg["email"],
         "address":{"@type":"PostalAddress","streetAddress":cfg["street"],"postalCode":cfg["postal_code"],"addressLocality":cfg["city"],"addressCountry":"DE"},
         "areaServed":areas,"description":"Gebäude-, Gewerbe- und Haushaltsreinigung für Senioren in Neu-Ulm und Ulm, weitere Einsatzorte nach Absprache.",
         "hasOfferCatalog":{"@type":"OfferCatalog","name":"Reinigungsleistungen","itemListElement":[{"@type":"Offer","itemOffered":{"@type":"Service","name":s["title"],"url":base+"/leistungen/"+s["slug"]+"/"}} for s in services]}}
    website={"@type":"WebSite","@id":websiteid,"url":base+"/","name":cfg["name"],"inLanguage":"de-DE","publisher":{"@id":bizid}}
    webpage={"@type":"WebPage","@id":base+page+"#webpage","url":base+page,"name":title,"description":description,
             "isPartOf":{"@id":websiteid},"inLanguage":"de-DE","about":{"@id":bizid}}
    if page!="/":
        image=page_photo(service["slug"] if service else "einsatzgebiet")
        webpage["primaryImageOfPage"]={"@type":"ImageObject","url":base+image["src"],"width":image["width"],"height":image["height"]}
    graph=[org,website,webpage]
    if page!="/":
        label=service["title"] if service else "Einsatzgebiet"
        crumbid=base+page+"#breadcrumb"
        graph.append({"@type":"BreadcrumbList","@id":crumbid,"itemListElement":[
            {"@type":"ListItem","position":1,"name":"Startseite","item":base+"/"},
            {"@type":"ListItem","position":2,"name":label,"item":base+page}]})
        webpage["breadcrumb"]={"@id":crumbid}
    if service:
        serviceid=base+page+"#service"
        graph.append({"@type":"Service","@id":serviceid,"name":service["title"],"serviceType":service["title"],
          "description":service["intro"],"url":base+page,"image":base+page_photo(service["slug"])["src"],"provider":{"@id":bizid},"areaServed":areas})
        webpage["mainEntity"]={"@id":serviceid}
    return '<script type="application/ld+json">'+json.dumps({"@context":"https://schema.org","@graph":graph},ensure_ascii=False).replace("</","<\\/")+'</script>'

from extra_services import extra_seo
SEO.update(extra_seo())
# Existing path is retained; distinguish its general recurring intent from the dedicated office page.
SEO["unterhaltsreinigung"]["heading"]="Unterhaltsreinigung in Neu-Ulm und Ulm"
SEO["unterhaltsreinigung"]["title"]="Unterhaltsreinigung Neu-Ulm & Ulm | Genschel Objektservice"

SEO["parkhausreinigung"]["title"]="Tiefgaragen- & Parkhausreinigung Neu-Ulm | Genschel"
SEO["lagerreinigung"]["title"]="Lager- & Hallenreinigung Neu-Ulm | Genschel"
SEO["containerreinigung"]["title"]="Containerreinigung Neu-Ulm | Genschel Objektservice"
SEO["verkaufsflaechenreinigung"]["title"]="Einzelhandelsreinigung Neu-Ulm | Genschel Objektservice"
