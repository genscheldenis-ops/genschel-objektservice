# Genschel Objektservice – Website

Statische HTML-Website für GitHub und Cloudflare Workers (Static Assets); auch mit Pages kompatibel. Kein Framework, keine externen Schriftarten, keine Tracking- oder Formular-Drittanbieter. Die Inhalte sind vorgerendert und ohne JavaScript lesbar. Das JavaScript steuert die mobile Navigation, die animierten Kennzahlen, die transparente Navigation der Startseite, den Reinigungsplaner und das Erstellen einer E-Mail-Anfrage.

## Vorschau auf dem Mac

Im entpackten Projektordner im Terminal:

    python3 -m http.server 8080 --directory public

Dann im Browser http://localhost:8080 öffnen. Mit Ctrl+C beenden. Bitte nicht einfach einzelne HTML-Dateien per Doppelklick öffnen: Die Navigation verwendet absolute Website-Pfade.

## Bestehendes GitHub- und Cloudflare-Projekt aktualisieren

Dieses Projekt ist die Version 8 (Produktionsfreigabe) auf Basis von Version 7 mit klarer Gewerbeausrichtung, dunkelblauem Reinigungsplaner und Gewerbebereich, hellblauem Seniorenbereich bis zum Footer sowie dezenten Seifenblasen, bildschirmfüllendem Startseitenfoto, animiertem Kennzahlenbereich, 15 bebilderten Reinigungsarten und ausgebauter technischer und lokaler SEO. Die bestehende Cloudflare-Workers-Anwendung bleibt bestehen.

1. Im GitHub-Repository `genschel-objektservice` den Branch `main` öffnen.
2. Unter Add file → Upload files die Ordner `public`, `tools` und `legal` sowie die Dateien `README.md`, `site.json`, `SEO-Freigabe.md` und `BILDMATERIAL.md` von dieser Version auf der obersten Repository-Ebene hochladen. GitHub zeigt die geänderten Dateien und neuen Bilder an.
3. `wrangler.jsonc` ist für Cloudflare Workers vorbereitet. Nur wenn im bestehenden Repository noch keine Konfigurationsdatei vorhanden ist, diese ebenfalls hochladen. Eine bereits funktionierende Konfiguration nicht ersetzen.
4. Commit changes. Cloudflare soll automatisch die Änderungen von `main` ausrollen.
5. Cloudflare: Die bestehende App unter Workers & Pages → Deployments öffnen und erst nach erfolgreichem Deployment die URL testen. Ein erneutes Anlegen ist nicht erforderlich.

Cloudflare Workers: Build command `python3 tools/build.py && python3 tools/audit.py`, Deploy command `npx wrangler deploy`, Repository-Wurzel als Root directory. Der Build erstellt und prüft die Produktionsdateien automatisch vor dem Deployment. Die Konfigurationsdatei definiert `./public` als statisches Verzeichnis.

Cloudflare-Dokumentation: https://developers.cloudflare.com/workers/static-assets/

**Produktionskonfiguration:** Der Inhaber hat die Veröffentlichung der auf seinen Angaben basierenden Rechtstexte und die Google-Freigabe am 27. Dezember 2026 ausdrücklich bestätigt. Die Texte sind nicht anwaltlich geprüft.

## Domain & E-Mail

Die Hauptdomain https://genschel-objektservice.de und die www-Variante sind mit Cloudflare Workers verbunden. Die E-Mail bleibt bei IONOS. Die Domain-Property in Google Search Console wurde über DNS erfolgreich bestätigt.

Für eigene Domains an Cloudflare Workers: https://developers.cloudflare.com/workers/configuration/routing/custom-domains/
Wichtig: Bei DNS-Änderungen die bestehenden MX-, SPF-, DKIM- und gegebenenfalls DMARC-Einträge des E-Mail-Anbieters erhalten. Erst Mail- und DNS-Konfiguration prüfen, danach Nameserver oder DNS ändern.

## Veröffentlichung & SEO

Die Produktionsfreigabe ist in `site.json` aktiviert. Impressum und Datenschutzerklärung befinden sich in `legal/`. Bei Änderungen an Unternehmensdaten oder eingesetzten Diensten die Rechtstexte entsprechend prüfen und aktualisieren.

- `python3 tools/build.py` ausführen und die aktualisierten Dateien im Ordner public/ committen. Dabei werden selbstreferenzierende Canonicals, URL-basierte Open Graph-Metadaten, XML-Sitemap, robots.txt und LocalBusiness-/Service-/Breadcrumb-Strukturdaten erzeugt. Die Inhaltsseiten sind indexierbar; Impressum, Datenschutz und 404 bleiben von der Indexierung ausgeschlossen.
- Die DNS-verifizierte Domain-Property in Google Search Console verwenden, die Sitemap einreichen und die Indexierung prüfen.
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

Nach Änderungen an Python-, JSON- oder Rechtstextdateien lokal `python3 tools/build.py` und `python3 tools/audit.py` ausführen. Cloudflare erledigt dies beim Deployment ebenfalls automatisch; so sind auch neue generierte HTML-Dateien und die aktuelle Sitemap im Deployment enthalten.

Der Reinigungsplaner übergibt die gewählte Kundengruppe, Leistung und Häufigkeit lokal an das Anfrageformular. Er berechnet keine Preise und versendet keine Daten. Das Formular öffnet eine vorausgefüllte E-Mail im E-Mail-Programm des Kunden. Es sendet keine Anfrage automatisch. Funktioniert der E-Mail-Client nicht, können Kunden direkt die sichtbare Mailadresse oder Telefonnummer verwenden.


## Automatische Deployments

Wenn Cloudflare keine neuen Uploads übernimmt, die GitHub-App „Cloudflare Workers and Pages“ für dieses Repository freigeben. Nach der Wiederverbindung einen neuen Commit auf `main` erstellen und unter Deployments den Build prüfen.

Version 7 lädt auf der Startseite `public/assets/styles-v7.css` und `public/assets/site-v7.js`, damit Browser nach dem Update nicht die alten Dateien aus ihrem Cache laden. Die Leistungsunterseiten behalten ihre bisherige Gestaltung und die bisherigen Assets.
