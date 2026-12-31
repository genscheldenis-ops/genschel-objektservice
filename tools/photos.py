"""Representative imagery, not photographs of actual employees or customers."""
ALT = {
 "unterhaltsreinigung": "Reinigungskraft saugt einen gewerblichen Besprechungsraum",
 "bueroreinigung": "Reinigung einer Schreibtischoberfläche mit einem blauen Tuch",
 "glasreinigung": "Glasreinigung mit Fensterabzieher an einer zugänglichen Glasfläche",
 "grundreinigung": "Gründliche Reinigung eines beanspruchten Bodens",
 "praxisreinigung": "Allgemeine Oberflächenreinigung in einem Praxisraum",
 "treppenhausreinigung": "Reinigung eines Treppenabsatzes in einem Mehrfamilienhaus",
 "lagerreinigung": "Bodenreinigung in einem Lagergang",
 "bauendreinigung": "Staubsaugen in einem frisch renovierten Raum",
 "fitnessstudioreinigung": "Reinigung einer zugänglichen Trainingsgeräteoberfläche",
 "verkaufsflaechenreinigung": "Bodenreinigung in einem Ladengeschäft",
 "teppichreinigung": "Reinigung einer gepolsterten Sitzfläche",
 "parkhausreinigung": "Bodenreinigung in einer Tiefgarage",
 "ferienwohnungsreinigung": "Reinigung einer Küchenarbeitsfläche in einer Ferienwohnung",
 "containerreinigung": "Innenreinigung eines Bürocontainers",
 "seniorenreinigung": "Helles, gepflegtes Wohnzimmer",
}
def service_image(slug, esc, size="card", eager=False):
    # The umbrella page uses the existing general image, not a duplicate service tile.
    if slug=="gebaeudereinigung": slug="treppenhausreinigung"
    sizes="(max-width: 580px) 94vw, (max-width: 900px) 46vw, 390px" if size=="card" else "(max-width: 790px) 94vw, 43vw"
    loading='fetchpriority="high"' if eager else 'loading="lazy"'
    return f'<img src="/assets/services/{slug}.jpg" srcset="/assets/services/{slug}-480.jpg 480w, /assets/services/{slug}.jpg 840w" sizes="{sizes}" width="840" height="630" alt="{esc(ALT[slug])} (Symbolbild)" {loading} decoding="async">'

# V19: individual image assets for every subpage.
PAGE_PHOTOS = {'unterhaltsreinigung': {'src': '/assets/unterhaltsreinigung-v19.jpg', 'width': 1500, 'height': 1000, 'alt': 'Saubere, aufgeräumte Gemeinschafts- und Arbeitsflächen eines modernen Gewerbeobjekts'}, 'bueroreinigung': {'src': '/assets/bueroreinigung-v19.jpg', 'width': 1500, 'height': 1000, 'alt': 'Saubere Schreibtische und gepflegte Arbeitsplätze in einem modernen Büro'}, 'seniorenreinigung': {'src': '/assets/seniorenreinigung-v19.jpg', 'width': 1500, 'height': 1000, 'alt': 'Einladendes, gepflegtes Wohnzimmer mit hellen Sitzmöbeln'}, 'grundreinigung': {'src': '/assets/grundreinigung-v19.jpg', 'width': 1500, 'height': 1000, 'alt': 'Gründlich gereinigter Steinboden in einem hellen Empfangsbereich'}, 'treppenhausreinigung': {'src': '/assets/treppenhausreinigung-v19.jpg', 'width': 1500, 'height': 1000, 'alt': 'Gepflegtes, helles Treppenhaus mit sauberen Stufen und Geländer'}, 'praxisreinigung': {'src': '/assets/praxisreinigung-v19.jpg', 'width': 1500, 'height': 1000, 'alt': 'Sauberer, freundlich gestalteter Empfangs- und Wartebereich einer Praxis'}, 'gebaeudereinigung': {'src': '/assets/gebaeudereinigung-v19.jpg', 'width': 1500, 'height': 1000, 'alt': 'Gepflegte Eingangshalle mit glatten Steinböden und gläsernem Eingang'}, 'lagerreinigung': {'src': '/assets/lagerreinigung-v19.jpg', 'width': 1500, 'height': 1000, 'alt': 'Sauberer Boden und ordentlich angelegte Lagergänge'}, 'glasreinigung': {'src': '/assets/glasreinigung-v19.jpg', 'width': 1500, 'height': 1000, 'alt': 'Klare, saubere Glasflächen eines modernen Geschäftsgebäudes'}, 'fitnessstudioreinigung': {'src': '/assets/fitnessstudioreinigung-v19.jpg', 'width': 1500, 'height': 1000, 'alt': 'Gepflegtes Fitnessstudio mit sauberen Trainingsflächen und Geräten'}, 'bauendreinigung': {'src': '/assets/bauendreinigung-v19.jpg', 'width': 1500, 'height': 1000, 'alt': 'Bezugsfertige, saubere Büroräume nach Abschluss von Bauarbeiten'}, 'containerreinigung': {'src': '/assets/containerreinigung-v19.jpg', 'width': 1500, 'height': 1000, 'alt': 'Gepflegter, sauberer Innenraum eines modularen Bürocontainers'}, 'verkaufsflaechenreinigung': {'src': '/assets/verkaufsflaechenreinigung-v19.jpg', 'width': 1500, 'height': 1000, 'alt': 'Ordentliche Verkaufsfläche mit sauberen Böden und gepflegten Oberflächen'}, 'einsatzgebiet': {'src': '/assets/einsatzgebiet-v19.jpg', 'width': 1500, 'height': 1000, 'alt': 'Illustrative süddeutsche Stadtansicht am Fluss mit Gewerbegebäuden'}, 'impressum': {'src': '/assets/impressum-v19.jpg', 'width': 1500, 'height': 1000, 'alt': 'Schlichte Schreibtischszene mit Notizbuch, Stift und Papier'}, 'datenschutz': {'src': '/assets/datenschutz-v19.jpg', 'width': 1500, 'height': 1000, 'alt': 'Aufgeräumter Schreibtisch mit geschlossenem Laptop und Notizbuch'}, 'teppichreinigung': {'src': '/assets/teppichreinigung-v19.jpg', 'width': 1500, 'height': 1000, 'alt': 'Saubere Polstermöbel und textiler Teppich im Empfangsbereich'}, '404': {'src': '/assets/404-v19.jpg', 'width': 1500, 'height': 1000, 'alt': 'Heller, gepflegter Flur mit einer Glastür'}, 'parkhausreinigung': {'src': '/assets/parkhausreinigung-v19.jpg', 'width': 1500, 'height': 1000, 'alt': 'Gepflegte Tiefgarage mit gereinigtem Betonboden'}, 'ferienwohnungsreinigung': {'src': '/assets/ferienwohnungsreinigung-v19.jpg', 'width': 1500, 'height': 1000, 'alt': 'Saubere, einladende Gästewohnung vor der Übergabe'}}
def page_photo(slug):
    return PAGE_PHOTOS[slug]

def page_image(slug, esc):
    photo=page_photo(slug)
    small=photo["src"].removesuffix(".jpg")+"-750.jpg"
    return f'<img src="{esc(photo["src"])}" srcset="{esc(small)} 750w, {esc(photo["src"])} {photo["width"]}w" sizes="(max-width: 850px) 100vw, 54vw" width="{photo["width"]}" height="{photo["height"]}" alt="{esc(photo["alt"])} (KI-generiertes Beispielmotiv)" fetchpriority="high" decoding="async">'
