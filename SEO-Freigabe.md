# SEO-Freigabe — Genschel Objektservice

## Technischer Stand

Die hellblaue Version enthält 21 HTML-Seiten, darunter 18 relevante Inhaltsseiten:
Startseite, Einsatzgebiet sowie 16 Leistungsunterseiten (15 bebilderte Einzelangebote und die allgemeine Gebäudereinigung). Jede Seite hat einen eindeutigen Titel, eine eigene Meta-Beschreibung und eine H1. Die Leistungsseiten enthalten spezifische, für Interessenten nützliche Inhalte und natürliche regionale Bezüge zu Neu-Ulm und Ulm. Alle Seiten sind ohne JavaScript lesbar.

Technische Verbesserungen:
- semantische HTML-Struktur und interne Verlinkungen;
- mobile Bildvarianten und passende Bildgrößen per srcset/sizes;
- verzögertes Laden des zweiten großen Fotos, initiales Hero-Bild mit hoher Ladepriorität;
- keine externen Schriftarten oder Tracking-Skripte;
- individueller Canonical, Open Graph und Social-Media-Vorschau nach Freigabe;
- JSON-LD: LocalBusiness, WebSite, WebPage, Services und BreadcrumbList;
- Sitemap mit ausschließlich den 18 indexierbaren Inhaltsseiten;
- eigene Einsatzgebietsseite statt massenhaft austauschbarer Stadtseiten.

Der isolierte Produktions-Test ergab 21 HTML-Seiten, 18 indexierbare URLs und 0 Probleme. Die Zahlenanimation wurde in Version 7 mit simuliertem Sichtbarkeitswechsel und ohne Animation bei reduzierter Bewegung getestet. Ein tatsächlicher Lighthouse-/PageSpeed-Score und Google-Indexierungsstatus wurden noch nicht gemessen.

## Google-Freigabe

Hauptdomain: **https://genschel-objektservice.de**. Domain und www-Variante sind mit Cloudflare verbunden. Die Google Search Console Domain-Property ist per DNS bestätigt. Am 27. Dezember 2026 bestätigte der Inhaber die Veröffentlichung der auf seinen Angaben basierenden Rechtstexte (keine anwaltliche Prüfung) und die Google-Freigabe.

Die Rechtstexte befinden sich in `legal/impressum.html` und `legal/datenschutz.html`. In `site.json` sind `legal_approved` und `publish_ready` aktiviert. Für spätere Aktualisierungen:

       python3 tools/build.py
       python3 tools/audit.py

Der Build erzeugt die Sitemap, selbstreferenzierende Canonicals, strukturierte Daten und entfernt den noindex-Header für die indexierbaren Seiten. Geänderte Quelldateien in das bestehende GitHub-Repository laden. Cloudflare-Buildkommando: `python3 tools/build.py && python3 tools/audit.py`. Cloudflare erzeugt die neuen Dateien vor dem Deployment; Deployment prüfen. Testadresse und Vorschau-Domains nach Möglichkeit deaktivieren oder schützen, sobald die eigene Domain funktioniert.

## Google nach dem Livegang

1. Google Search Console öffnen: https://search.google.com/search-console/
2. Die bereits bestätigte Domain-Property genschel-objektservice.de auswählen.
3. Den vorhandenen TXT-Wert zur DNS-Verifizierung und die E-Mail-DNS-Einträge beibehalten.
4. Nach erfolgreicher Verifizierung die Sitemap `https://genschel-objektservice.de/sitemap.xml` einreichen.
5. Über die URL-Prüfung Startseite und wichtige Leistungsseiten auf Abrufbarkeit prüfen und einmalig Indexierung beantragen. Google bestimmt die tatsächliche Indexierung und Rankings selbst.
6. Live-Leistung unter https://pagespeed.web.dev/ prüfen (mobil und Desktop). Rich Results Test: https://search.google.com/test/rich-results. Indexierung und Core Web Vitals regelmäßig in Search Console kontrollieren.
7. Ein echtes Google-Unternehmensprofil mit dem tatsächlichen Einsatzgebiet einrichten. Falls Kunden den Geschäftsstandort nicht besuchen, die Adresse in Google Business Profile ausblenden. Nur tatsächliche Standorte und echte Kundenbewertungen verwenden.

Offizielle Google-Quellen:
https://developers.google.com/search/docs/fundamentals/seo-starter-guide?hl=de
https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap
https://developers.google.com/search/docs/appearance/structured-data/local-business
https://developers.google.com/search/docs/crawling-indexing/ask-google-to-recrawl
https://support.google.com/business/answer/9157481
