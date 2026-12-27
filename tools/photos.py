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
