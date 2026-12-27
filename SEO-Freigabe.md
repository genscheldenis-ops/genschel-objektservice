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

Beide Build-Modi wurden automatisiert geprüft: Vorschau (21 HTML-Seiten, 928 Verweise, 0 Probleme) und isolierter Produktions-Test (21 HTML-Seiten, 944 Verweise, 18 indexierbare URLs, 0 Probleme). Die Zahlenanimation wurde mit simuliertem Sichtbarkeitswechsel und ohne Animation bei reduzierter Bewegung getestet. Die derzeit ausgelieferte öffentliche Verzeichnisstruktur ist die nicht indexierbare Vorschau. Ein tatsächlicher Lighthouse-/PageSpeed-Score und Google-Indexierungsstatus wurden nicht live gemessen.

## Vor der Google-Freigabe

Gewünschte Ziel-Domain: **https://genschel-objektservice.de** (bestätigt, laut Inhaber noch nicht registriert). Die Ziel-URL ist bereits in `site.json` eingetragen. Beide Freigabeschalter bleiben bis zur tatsächlichen Domain-Verbindung und endgültigen Prüfung der Rechtstexte auf false.

1. Die gewünschte eigene Domain registrieren und mit Cloudflare verbinden; HTTPS und E-Mail-Erreichbarkeit überprüfen. Beim Umstellen der Nameserver die bestehenden MX-/SPF-/DKIM-/DMARC-Einträge sichern.
2. Impressum und Datenschutzhinweise mit den tatsächlichen Unternehmens- und Hostingangaben abschließend prüfen. Die enthaltenen Entwürfe sind keine abschließend geprüften Rechtstexte.
3. Geprüfte HTML-Fragmente mit jeweils einer H1 in `legal/impressum.html` und `legal/datenschutz.html` speichern.
4. In `site.json` die bereits hinterlegte HTTPS-Domain überprüfen und erst dann `legal_approved` und `publish_ready` auf true setzen.
5. Lokal im Projektordner ausführen:

       python3 tools/build.py
       python3 tools/audit.py

   Der Build erzeugt die Sitemap, selbstreferenzierende Canonicals, strukturierte Daten und entfernt den noindex-Header für die indexierbaren Seiten. Die Vorschau darf nicht versehentlich als Produktionsdomain freigegeben werden.
6. Aktualisierte Dateien in das bestehende GitHub-Repository laden; Cloudflare-Deployment prüfen. Testadresse und Vorschau-Domains nach Möglichkeit deaktivieren oder schützen, sobald die eigene Domain funktioniert.

## Google nach dem Livegang

1. Google Search Console öffnen: https://search.google.com/search-console/
2. Als Domain-Property die finale Domain hinterlegen.
3. Google stellt einen TXT-Wert zur DNS-Verifizierung bereit. Diesen unverändert beim aktiven DNS-Anbieter hinzufügen. Keine bestehenden DNS-Einträge löschen.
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
