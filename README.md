# Genschel Objektservice – Website

Statische HTML-Website für GitHub und Cloudflare Pages. Kein Framework, keine externen Schriftarten, keine Tracking- oder Formular-Drittanbieter. Die Inhalte sind vorgerendert und ohne JavaScript lesbar. Das JavaScript steuert nur die mobile Navigation und das Erstellen einer E-Mail-Anfrage.

## Vorschau auf dem Mac

Im entpackten Projektordner im Terminal:

    python3 -m http.server 8080 --directory public

Dann im Browser http://localhost:8080 öffnen. Mit Ctrl+C beenden. Bitte nicht einfach einzelne HTML-Dateien per Doppelklick öffnen: Die Navigation verwendet absolute Website-Pfade.

## GitHub und Cloudflare Pages

1. Auf GitHub ein neues Repository erstellen, zum Beispiel `genschel-objektservice`. Ein privates Repository ist für den Entwurf sinnvoll.
2. Alle Dateien aus diesem Projekt (README.md, site.json, tools/, public/, .gitignore) in das Repository kopieren und auf den Branch `main` hochladen.
3. In Cloudflare ein **Pages-Projekt mit Git-Integration** erstellen und GitHub autorisieren. Das Repository auswählen.
4. Einstellungen:
   - Production branch: `main`
   - Framework preset: None
   - Build command: leer (alternativ `exit 0`)
   - Build output directory: `public`
   - Root directory: Repository-Wurzel
5. Deploy. Cloudflare stellt eine Vorschauadresse unter pages.dev bereit. Spätere Änderungen am main-Branch werden automatisch veröffentlicht.

Cloudflare-Dokumentation: https://developers.cloudflare.com/pages/get-started/git-integration/

**Wichtig: Die aktuelle Version ist eine Vorschau, nicht die endgültige öffentliche Website.** Kein Schutz vor Direktaufrufen: Vor einer öffentlichen Bereitstellung persönliche Angaben und Rechtstexte prüfen. Für eine private Vorschau ggf. Zugriffsbeschränkung konfigurieren.

## Domain & E-Mail

Vorgesehene Domain: genschel-objektservice.de – Eigentum, Verfügbarkeit und tatsächliche IONOS-Vertragskonfiguration noch prüfen. Die angegebene E-Mail-Adresse ist laut Inhaber bereits erreichbar. Eine Domain kann registriert sein und für E-Mail funktionieren, ohne eine verbundene Website zu haben.

Falls diese Domain bereits unter „Domain & SSL“ in IONOS erscheint, muss sie für die Website nicht erneut gekauft werden. Andernfalls kann eine verfügbare neue Domain separat registriert werden. Bestehende Domains müssen dafür nicht gelöscht werden.

Für eigene Domains in Cloudflare Pages: https://developers.cloudflare.com/pages/configuration/custom-domains/
Wichtig: Bei DNS-Änderungen die bestehenden MX-, SPF-, DKIM- und gegebenenfalls DMARC-Einträge des E-Mail-Anbieters erhalten. Erst Mail- und DNS-Konfiguration prüfen, danach Nameserver oder DNS ändern.

## Veröffentlichung & SEO

Im Entwurf werden absichtlich `noindex`-Anweisungen sowohl im HTML als auch in den Cloudflare-Headers gesetzt. Google soll diese Vorschau nicht indexieren. Die eigentliche SEO-Freigabe erfolgt mit der bestätigten Domain:

- Prüfen/ergänzen: Impressum, Datenschutz, tatsächliche Hosting-Konfiguration, Rechtsform, Umsatzsteuer-ID falls vorhanden, sonstige Pflichtangaben.
- Geprüfte Rechtstexte als HTML-Fragmente mit jeweils einer H1 in `legal/impressum.html` und `legal/datenschutz.html` speichern.
- In `site.json`: `production_url` auf die bestätigte HTTPS-Domain setzen und `legal_approved` sowie `publish_ready` erst nach Abschluss dieser Prüfungen auf `true` ändern.
- `python3 tools/build.py` ausführen und die aktualisierten Dateien im Ordner public/ committen. Dabei werden selbstreferenzierende Canonicals, URL-basierte Open Graph-Metadaten, XML-Sitemap, robots.txt und LocalBusiness-/Service-/Breadcrumb-Strukturdaten erzeugt. Die noindex-Anweisungen der Leistungsseiten werden entfernt.
- Die Website nach Veröffentlichung in Google Search Console als Domain-Property bestätigen, Sitemap einreichen und die Indexierung prüfen.
- Google Unternehmensprofil für den tatsächlichen Standort bzw. das tatsächliche Einsatzgebiet einrichten; einschlägige Richtlinien beachten (keine fiktiven Standorte).
- Nach Veröffentlichung PageSpeed Insights, Rich Results Test, Mobile Darstellung, HTTPS, Mail, Telefon, Indexierbarkeit und Links prüfen.

SEO ist technisch vorbereitet. Google garantiert weder eine Indexierung noch eine bestimmte Position. Wichtige Ranking-Signale entstehen auch durch echte Bewertungen, relevante Inhalte und seriöse Erwähnungen des Unternehmens.

Google SEO-Grundlagen: https://developers.google.com/search/docs/fundamentals/seo-starter-guide

## Inhalte bearbeiten

- `site.json`: Kontaktdaten und Freigabeparameter
- `tools/services.py`: sechs Leistungsbereiche, Beschreibungen, Einsatzorte
- `tools/build.py`: HTML-Struktur und Seitentexte
- `public/assets/styles.css`: Design und responsive Layouts
- `public/assets/site.js`: mobiles Menü und E-Mail-Anfrage
- `public/assets/*.jpg`: KI-generierte Symbolbilder (keine realen Mitarbeiterfotos)

Nach Änderungen an Python- oder JSON-Dateien `python3 tools/build.py` ausführen. Die generierten HTML-Dateien in `public/` sind das tatsächlich veröffentlichte Ergebnis.

Das Formular öffnet eine vorausgefüllte E-Mail im E-Mail-Programm des Kunden. Es sendet keine Anfrage automatisch. Funktioniert der E-Mail-Client nicht, können Kunden direkt die sichtbare Mailadresse oder Telefonnummer verwenden.
