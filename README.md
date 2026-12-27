# Genschel Objektservice – Website

Statische HTML-Website für GitHub und Cloudflare Workers (Static Assets); auch mit Pages kompatibel. Kein Framework, keine externen Schriftarten, keine Tracking- oder Formular-Drittanbieter. Die Inhalte sind vorgerendert und ohne JavaScript lesbar. Das JavaScript steuert die mobile Navigation, die animierten Kennzahlen, die transparente Navigation der Startseite, den Reinigungsplaner und das Erstellen einer E-Mail-Anfrage.

## Vorschau auf dem Mac

Im entpackten Projektordner im Terminal:

    python3 -m http.server 8080 --directory public

Dann im Browser http://localhost:8080 öffnen. Mit Ctrl+C beenden. Bitte nicht einfach einzelne HTML-Dateien per Doppelklick öffnen: Die Navigation verwendet absolute Website-Pfade.

## Bestehendes GitHub- und Cloudflare-Projekt aktualisieren

Dieses Projekt ist die Version 7 mit klarer Gewerbeausrichtung, dunkelblauem Reinigungsplaner und Gewerbebereich, hellblauem Seniorenbereich bis zum Footer sowie dezenten Seifenblasen, bildschirmfüllendem Startseitenfoto, animiertem Kennzahlenbereich, 15 bebilderten Reinigungsarten und ausgebauter technischer und lokaler SEO. Die bestehende Cloudflare-Workers-Anwendung bleibt bestehen.

1. Im GitHub-Repository `genschel-objektservice` den Branch `main` öffnen.
2. Unter Add file → Upload files die Ordner `public` und `tools` sowie die Dateien `README.md`, `site.json`, `SEO-Freigabe.md` und `BILDMATERIAL.md` von dieser Version auf der obersten Repository-Ebene hochladen. GitHub zeigt die geänderten Dateien und neuen Bilder an.
3. `wrangler.jsonc` ist für Cloudflare Workers vorbereitet. Nur wenn im bestehenden Repository noch keine Konfigurationsdatei vorhanden ist, diese ebenfalls hochladen. Eine bereits funktionierende Konfiguration nicht ersetzen.
4. Commit changes. Cloudflare soll automatisch die Änderungen von `main` ausrollen.
5. Cloudflare: Die bestehende App unter Workers & Pages → Deployments öffnen und erst nach erfolgreichem Deployment die URL testen. Ein erneutes Anlegen ist nicht erforderlich.

Für eine neue Workers-App: Build command leer oder `exit 0`, Deploy command `npx wrangler deploy`, Repository-Wurzel als Root directory. Die Konfigurationsdatei definiert `./public` als statisches Verzeichnis.

Cloudflare-Dokumentation: https://developers.cloudflare.com/workers/static-assets/

**Wichtig: Die aktuelle Version ist weiterhin als Vorschau markiert.** Kein Schutz vor Direktaufrufen: Vor der endgültigen öffentlichen Freigabe persönliche Angaben und Rechtstexte prüfen. Für eine private Vorschau ggf. Zugriffsbeschränkung konfigurieren.

## Domain & E-Mail

Gewünschte Domain (vom Inhaber bestätigt): genschel-objektservice.de. Laut Inhaber noch nicht registriert; Verfügbarkeit und tatsächliche IONOS-Vertragskonfiguration noch prüfen. Die Ziel-URL https://genschel-objektservice.de ist bereits in site.json hinterlegt; dies registriert oder verbindet die Domain nicht. Die angegebene E-Mail-Adresse ist laut Inhaber bereits erreichbar. Eine Domain kann registriert sein und für E-Mail funktionieren, ohne eine verbundene Website zu haben.

Falls diese Domain bereits unter „Domain & SSL“ in IONOS erscheint, muss sie für die Website nicht erneut gekauft werden. Andernfalls kann eine verfügbare neue Domain separat registriert werden. Bestehende Domains müssen dafür nicht gelöscht werden.

Für eigene Domains an Cloudflare Workers: https://developers.cloudflare.com/workers/configuration/routing/custom-domains/
Wichtig: Bei DNS-Änderungen die bestehenden MX-, SPF-, DKIM- und gegebenenfalls DMARC-Einträge des E-Mail-Anbieters erhalten. Erst Mail- und DNS-Konfiguration prüfen, danach Nameserver oder DNS ändern.

## Veröffentlichung & SEO

Im Entwurf werden absichtlich `noindex`-Anweisungen sowohl im HTML als auch in den Cloudflare-Headers gesetzt. Google soll diese Vorschau nicht indexieren. Die eigentliche SEO-Freigabe erfolgt erst, wenn die gewünschte Domain tatsächlich registriert, verbunden und erreichbar ist:

- Prüfen/ergänzen: Impressum, Datenschutz, tatsächliche Hosting-Konfiguration, Rechtsform, Umsatzsteuer-ID falls vorhanden, sonstige Pflichtangaben.
- Geprüfte Rechtstexte als HTML-Fragmente mit jeweils einer H1 in `legal/impressum.html` und `legal/datenschutz.html` speichern.
- In `site.json` ist `production_url` bereits auf `https://genschel-objektservice.de` gesetzt. `legal_approved` sowie `publish_ready` erst nach Abschluss dieser Prüfungen auf `true` ändern.
- `python3 tools/build.py` ausführen und die aktualisierten Dateien im Ordner public/ committen. Dabei werden selbstreferenzierende Canonicals, URL-basierte Open Graph-Metadaten, XML-Sitemap, robots.txt und LocalBusiness-/Service-/Breadcrumb-Strukturdaten erzeugt. Die noindex-Anweisungen der Leistungsseiten werden entfernt.
- Die Website nach Veröffentlichung in Google Search Console als Domain-Property bestätigen, Sitemap einreichen und die Indexierung prüfen.
- Google Unternehmensprofil für den tatsächlichen Standort bzw. das tatsächliche Einsatzgebiet einrichten; einschlägige Richtlinien beachten (keine fiktiven Standorte).
- Nach Veröffentlichung PageSpeed Insights, Rich Results Test, Mobile Darstellung, HTTPS, Mail, Telefon, Indexierbarkeit und Links prüfen.

SEO ist technisch vorbereitet. Google garantiert weder eine Indexierung noch eine bestimmte Position. Wichtige Ranking-Signale entstehen auch durch echte Bewertungen, relevante Inhalte und seriöse Erwähnungen des Unternehmens.

Google SEO-Grundlagen: https://developers.google.com/search/docs/fundamentals/seo-starter-guide

## Inhalte bearbeiten

- `site.json`: Kontaktdaten, vier bestätigte Kennzahlen und Freigabeparameter. Kennzahlen aktuell und sachlich korrekt halten.
- `tools/services.py` und `tools/extra_services.py`: 16 Leistungsseiten einschließlich allgemeiner Gebäudereinigung; 15 bebilderte Kacheln auf der Startseite.
- `tools/build.py`: HTML-Struktur, SEO und Seitentexte
- `tools/home.py`: Aufbau der Startseite und Reinigungsplaner
- `tools/seo.py`: individuelle SEO-Titel, Beschreibungen, Leistungsinhalte und strukturierte Daten
- `tools/audit.py`: automatisierte Prüfung der Seiten, Linkziele, Sitemap, Canonicals, strukturierten Daten und Indexierbarkeit
- `public/assets/styles.css`: Design und responsive Layouts
- `public/assets/site.js`: mobiles Menü und E-Mail-Anfrage
- `public/assets/*.jpg` und `public/assets/services/*.jpg`: KI-generierte Symbolbilder (keine realen Mitarbeiterfotos), responsive Größen, siehe `BILDMATERIAL.md`.
- `tools/photos.py`: Bildzuordnung und Alt-Texte für die Leistungsseiten.
- `tools/preview.py`: eigenständige lokale HTML-Vorschau erzeugen (nicht für den Upload auf GitHub erforderlich).

Nach Änderungen an Python- oder JSON-Dateien `python3 tools/build.py` ausführen. Die generierten HTML-Dateien in `public/` sind das tatsächlich veröffentlichte Ergebnis. Nach dem Build `python3 tools/audit.py` ausführen.

Der Reinigungsplaner übergibt die gewählte Kundengruppe, Leistung und Häufigkeit lokal an das Anfrageformular. Er berechnet keine Preise und versendet keine Daten. Das Formular öffnet eine vorausgefüllte E-Mail im E-Mail-Programm des Kunden. Es sendet keine Anfrage automatisch. Funktioniert der E-Mail-Client nicht, können Kunden direkt die sichtbare Mailadresse oder Telefonnummer verwenden.


## Automatische Deployments

Wenn Cloudflare keine neuen Uploads übernimmt, die GitHub-App „Cloudflare Workers and Pages“ für dieses Repository freigeben. Nach der Wiederverbindung einen neuen Commit auf `main` erstellen und unter Deployments den Build prüfen.

Version 7 lädt auf der Startseite `public/assets/styles-v7.css` und `public/assets/site-v7.js`, damit Browser nach dem Update nicht die alten Dateien aus ihrem Cache laden. Die Leistungsunterseiten behalten ihre bisherige Gestaltung und die bisherigen Assets.
