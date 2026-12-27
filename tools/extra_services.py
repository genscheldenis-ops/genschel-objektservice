"""Specific standard-cleaning services; no hazardous or specialist procedures."""

EXTRA = [
 dict(slug="bueroreinigung", title="Büroreinigung", short="Gepflegte Arbeitsplätze, Besprechungsräume, Küchen und Sanitärbereiche.", tag="Büros & Kanzleien", seo="Büroreinigung", icon="u",
      intro="Ob kleines Büro, Kanzlei oder größere Bürofläche: Wir reinigen die vereinbarten Räume so, dass die Reinigung zum Arbeitsalltag Ihres Unternehmens passt.",
      tasks=["Arbeitsplätze und zugängliche Oberflächen", "Besprechungs- und Empfangsräume", "Teeküchen, Pausenräume und Sanitärbereiche", "Staubsaugen, Wischen und Abfallbehälter", "Reinigungsintervalle nach Vereinbarung"],
      clients=["Büros", "Kanzleien", "Verwaltungen", "Coworking-Flächen"], detail="Reinigungszeiten, Schlüsselübergabe und freigegebene Arbeitsflächen stimmen wir vorab ab. Persönliche Unterlagen und technische Geräte werden nur nach eindeutiger Vereinbarung behandelt."),
 dict(slug="praxisreinigung", title="Praxisreinigung", short="Allgemeine Reinigung von Empfang, Wartezimmern und Praxisräumen nach Absprache.", tag="Medizinische Einrichtungen", seo="Praxisreinigung", icon="u",
      intro="Gepflegte Praxisräume tragen zu einem angenehmen Empfang für Patienten und Mitarbeitende bei. Wir übernehmen die allgemeine, vereinbarte Reinigung und stimmen die zulässigen Tätigkeiten auf die Vorgaben Ihrer Praxis ab.",
      tasks=["Wartezimmer und Empfangsbereiche", "Flure und zugängliche Bodenflächen", "Sanitär- und Aufenthaltsräume", "Freigegebene Oberflächen nach Praxisvorgaben", "Reinigung außerhalb oder zwischen vereinbarten Sprechzeiten"],
      clients=["Arztpraxen", "Zahnarztpraxen", "Therapie- und Physiotherapiepraxen"],detail="Ausschließlich allgemeine Reinigung nach Abstimmung. Keine Aufbereitung von Medizinprodukten, Spezialdesinfektion, Reinigung von kontaminierten Bereichen oder medizinischen Geräten."),
 dict(slug="treppenhausreinigung", title="Treppenhausreinigung", short="Saubere Eingänge, Treppen, Handläufe und gemeinschaftliche Flächen.", tag="Hausverwaltungen", seo="Treppenhausreinigung", icon="g",
      intro="Treppenhäuser und Eingänge werden täglich genutzt. Mit einer abgestimmten regelmäßigen Reinigung unterstützen wir Hausverwaltungen bei einem gepflegten Erscheinungsbild ihrer Immobilien.",
      tasks=["Treppenstufen und Podeste", "Eingangsbereiche und Flure", "Handläufe und zugängliche Geländer", "Aufzugskabinen und gemeinschaftliche Flächen", "Entfernung gewöhnlicher Verschmutzungen"],
      clients=["Hausverwaltungen", "Wohnanlagen", "Gewerbeimmobilien", "Eigentümergemeinschaften"], detail="Für ein Angebot benötigen wir unter anderem die Anzahl der Etagen, Treppenhäuser und Reinigungsintervalle. Hausmeisterarbeiten gehören nicht zur Reinigung."),
 dict(slug="lagerreinigung", title="Lager- & Hallenreinigung", short="Reinigung zugänglicher Verkehrswege, Lagerböden und allgemeiner Hallenflächen.", tag="Lager & Gewerbehallen", seo="Lagerreinigung und Hallenreinigung", icon="g",
      intro="In Lager- und Gewerbehallen sorgen gereinigte Verkehrs- und Arbeitsflächen für ein gepflegtes Umfeld. Wir stimmen die Reinigung der zugänglichen Bereiche auf den Betriebsablauf ab.",
      tasks=["Freigegebene Lager- und Hallenböden", "Gänge und Verkehrsflächen", "Aufenthaltsräume und Sanitärbereiche", "Entfernung gewöhnlicher Staub- und Schmutzspuren", "Regelmäßige oder einmalige Reinigung"],
      clients=["Lagerbetriebe", "Logistik", "Handwerksbetriebe", "Gewerbehallen"],detail="Wir übernehmen keine Reinigung von Produktionsmaschinen, Gefahrstoffen oder Bereichen mit speziellen technischen Anforderungen."),
 dict(slug="fitnessstudioreinigung", title="Fitnessstudio- & Sportstättenreinigung", short="Reinigung von Trainingsflächen, Umkleiden, Duschen und Empfangsbereichen.", tag="Sport & Freizeit", seo="Fitnessstudioreinigung", icon="u",
      intro="Sport- und Fitnessflächen werden intensiv genutzt. Wir stimmen die allgemeine Reinigung von Trainingsbereichen, Nebenräumen und Sanitärflächen auf Öffnungszeiten und Nutzungsfrequenz ab.",
      tasks=["Trainingsflächen und freigegebene Geräteoberflächen", "Umkleiden, Duschen und Toiletten", "Empfang und Aufenthaltsbereiche", "Spiegel und zugängliche Glasflächen", "Böden gemäß Material und Vereinbarung"],
      clients=["Fitnessstudios", "Sportstudios", "Vereinsräume", "Sportstätten"],detail="Reinigungsmittel und Materialverträglichkeit werden auf geeignete Oberflächen abgestimmt. Technische Wartung und Spezialdesinfektion sind nicht enthalten."),
 dict(slug="verkaufsflaechenreinigung", title="Einzelhandels- & Verkaufsflächenreinigung", short="Gereinigte Ladenflächen, Eingänge, Ausstellungsräume und Kundenbereiche.", tag="Verkauf & Ausstellung", seo="Einzelhandelsreinigung", icon="u",
      intro="Ob Geschäft, Showroom oder Autohaus: Ein gepflegter Kundenbereich gehört zum ersten Eindruck. Wir reinigen die vereinbarten zugänglichen Flächen passend zu Ihrem Geschäftsbetrieb.",
      tasks=["Verkaufs- und Ausstellungsböden", "Eingangs- und Kassenbereiche", "Zugängliche Ablagen und Oberflächen", "Personal- und Sanitärbereiche", "Schaufenster nach Absprache"],
      clients=["Einzelhandel", "Autohäuser", "Showrooms", "Filialbetriebe"], detail="Waren, Ausstellungsstücke und empfindliche Einrichtung werden nur nach konkreter Absprache behandelt. Fahrzeugreinigung ist nicht Gegenstand dieses Angebots."),
 dict(slug="teppichreinigung", title="Teppich- & Polsterreinigung", short="Materialgerechte Reinigung geeigneter Teppichböden und Polsteroberflächen.", tag="Textile Oberflächen", seo="Teppich- und Polsterreinigung", icon="i",
      intro="Textile Oberflächen benötigen eine auf das Material abgestimmte Pflege. Wir prüfen vorab, welche gewöhnlichen Verschmutzungen und geeigneten Oberflächen im vereinbarten Umfang gereinigt werden können.",
      tasks=["Absaugen zugänglicher Teppichböden", "Reinigung geeigneter Polsteroberflächen", "Behandlung gewöhnlicher Verschmutzungen nach Materialprüfung", "Pflege textiler Büro- und Empfangsflächen", "Abstimmung des geeigneten Verfahrens"],
      clients=["Büros", "Praxen", "Warteräume", "Gewerbe", "Seniorenhaushalte"], detail="Entscheidend sind Material, Pflegehinweise und Zustand. Aufwendige Spezialverfahren und garantierte vollständige Fleckenentfernung werden nicht zugesagt."),
 dict(slug="parkhausreinigung", title="Tiefgaragen- & Parkhausreinigung", short="Allgemeine Reinigung freigegebener Park- und Verkehrsflächen nach Absprache.", tag="Parkflächen & Immobilien", seo="Tiefgaragenreinigung und Parkhausreinigung", icon="g",
      intro="Parkhäuser und Tiefgaragen sind stark beanspruchte Gemeinschaftsflächen. Wir übernehmen die vereinbarte allgemeine Reinigung auf sicheren, freigegebenen Flächen.",
      tasks=["Entfernung gewöhnlichen losen Schmutzes", "Zugängliche Fahr- und Gehbereiche", "Eingänge und Treppenbereiche", "Abgestimmte Bodenreinigung geeigneter Flächen", "Einmalige oder regelmäßige Einsätze nach Prüfung"],
      clients=["Hausverwaltungen", "Parkhausbetreiber", "Gewerbeimmobilien"], detail="Die Flächen müssen sicher zugänglich sein. Öl- und Gefahrstoffbeseitigung, Sanierung und spezielle technische Verfahren sind nicht enthalten."),
 dict(slug="ferienwohnungsreinigung", title="Ferienwohnungs- & Übergabereinigung", short="Saubere Unterkünfte und Räume vor der nächsten Nutzung oder Übergabe.", tag="Ferienunterkünfte & Immobilien", seo="Ferienwohnungsreinigung", icon="b",
      intro="Für gewerblich vermietete Ferienwohnungen und Apartments übernehmen wir die vereinbarte Reinigung zwischen Aufenthalten oder vor einer Objektübergabe. Der Umfang wird passend zur Belegung geplant.",
      tasks=["Reinigung von Wohn- und Schlafräumen", "Küche und Sanitärbereiche", "Böden und zugängliche Oberflächen", "Reinigung vor vereinbarten Übergabeterminen", "Einmalige oder wiederkehrende Reinigung"],
      clients=["Ferienwohnungsbetreiber", "Apartmentanbieter", "Immobilienunternehmen", "Hausverwaltungen"], detail="Wäschewechsel und andere Zusatzleistungen werden nur bei ausdrücklicher Vereinbarung übernommen. Betreuungs- oder Hausmeisterdienstleistungen sind nicht enthalten."),
 dict(slug="containerreinigung", title="Container- & Baustellenbüroreinigung", short="Reinigung von Büro-, Aufenthalts- und Sanitärcontainern.", tag="Mobile Arbeitsräume", seo="Containerreinigung für Baustellenbüros", icon="b",
      intro="Auch mobile Büros und Aufenthaltsräume auf Baustellen benötigen eine regelmäßige Reinigung. Wir reinigen die zugänglichen Innenflächen von Büro- und Sanitärcontainern nach Vereinbarung.",
      tasks=["Böden in Bürocontainern", "Schreibtische und zugängliche Oberflächen", "Aufenthalts- und Küchenbereiche", "Sanitärcontainer", "Regelmäßige und abschließende Innenreinigung"],
      clients=["Bauunternehmen", "Handwerksbetriebe", "Betreiber von Bürocontainern"], detail="Das Angebot betrifft normale Innenreinigung mobiler Räume. Keine Fracht-, Tank-, Industriecontainer- oder Gefahrstoffreinigung."),
]

# Each item has distinct text rather than near-duplicate location pages.
EXTRA_COPY={
 "bueroreinigung": [
  ("Reinigung passend zum Büroalltag","Die Reinigung kann auf Bürozeiten, gemeinsam genutzte Arbeitsbereiche und die jeweilige Raumbelegung abgestimmt werden. So lassen sich etwa stark frequentierte Sanitärbereiche häufiger einplanen."),
  ("Arbeitsflächen und Besprechungsräume","Neben Böden gehören zugängliche Oberflächen, Küchen und Besprechungsräume zum vereinbarten Umfang. Freigaben für Schreibtische und vertrauliche Unterlagen klären wir vor Auftragsbeginn."),
  ("Angaben für ein Angebot","Teilen Sie uns die Bürogröße, Anzahl der Räume und Sanitärbereiche, gewünschte Intervalle sowie bevorzugte Reinigungszeiten mit.")],
 "praxisreinigung":[
  ("Allgemeine Reinigung für Praxisräume","Wartebereiche, Empfang, Flure und freigegebene Oberflächen werden entsprechend der abgestimmten Reinigungsaufgaben gepflegt. Wir berücksichtigen die individuellen Praxisvorgaben."),
  ("Abgrenzung zur medizinischen Spezialreinigung","Die Aufbereitung medizinischer Instrumente, Spezialdesinfektion und kontaminierte Bereiche sind keine Standardreinigung. Die allgemeinen Tätigkeiten werden deshalb vorher eindeutig abgegrenzt."),
  ("Welche Informationen brauchen wir?","Beschreiben Sie die Art der Praxis, Raumaufteilung, Bodenbeläge, Öffnungszeiten und die für die Reinigung geltenden Vorgaben.")],
 "treppenhausreinigung":[
  ("Gemeinschaftsflächen regelmäßig reinigen","Treppen, Landungen, Eingänge und Handläufe werden je nach Nutzung und Verschmutzung in einem vereinbarten Rhythmus gereinigt."),
  ("Für mehrere Gebäude oder einzelne Objekte","Die Hausverwaltung kann uns sowohl ein einzelnes Treppenhaus als auch mehrere Immobilien anfragen. Die Freigabe und Zugänglichkeit der Flächen werden pro Objekt abgestimmt."),
  ("Aufmaß und Reinigungsumfang","Anzahl der Eingänge, Etagen, Bodenmaterial und zusätzlicher Gemeinschaftsflächen helfen uns, die benötigte Leistung abzuschätzen.")],
 "lagerreinigung":[
  ("Reinigung zwischen den Arbeitsabläufen","Die zu reinigenden Flächen werden so abgestimmt, dass Lagerbetrieb und Warenausgabe berücksichtigt werden. Arbeitsbereiche müssen hierfür freigegeben sein."),
  ("Hallenböden und Verkehrsflächen","Geeignete Böden und zugängliche Wege lassen sich je nach Belag und Verschmutzungsgrad reinigen. Spezialarbeiten an Maschinen oder technischen Anlagen übernehmen wir nicht."),
  ("Flächen und Zugang klären","Für die Kalkulation sind Hallengröße, Lagerbelegung, Bodenart, betriebliche Zugangsregeln und gewünschter Reinigungstermin wichtig.")],
 "fitnessstudioreinigung":[
  ("Trainings- und Gemeinschaftsflächen","Böden und vereinbarte Geräteoberflächen können entsprechend der Nutzung in den allgemeinen Reinigungsplan aufgenommen werden. Gerätewartung zählt nicht dazu."),
  ("Umkleiden und Duschen","Besonders häufig genutzte Bereiche werden nach individuellen Vorgaben und den geeigneten Materialien gereinigt. Reinigung und betriebliche Hygieneanforderungen werden vorab abgestimmt."),
  ("Reinigung zu passenden Zeiten","Nennen Sie uns die Öffnungszeiten, Flächengröße, Anzahl der Sanitärbereiche und gewünschten Intervalle.")],
 "verkaufsflaechenreinigung":[
  ("Reinigung für Kundenbereiche","Flure, Eingänge, Verkaufsflächen und Schaufenster werden nach Vereinbarung gereinigt, damit der Kundenbereich einen gepflegten Eindruck vermittelt."),
  ("Anpassung an Ihren Geschäftsbetrieb","Reinigungszeiten können vor oder nach dem regulären Kundenverkehr abgestimmt werden. Empfindliche Ware und Ausstellungsstücke bleiben außerhalb des vereinbarten Umfangs."),
  ("Kapazität für einzelne Filialen oder Standorte","Für ein Angebot benötigen wir Verkaufsfläche, Bodenart, zusätzliche Personalräume, gewünschte Häufigkeit und gegebenenfalls Fensteranzahl.")],
 "teppichreinigung":[
  ("Textile Flächen nach Material prüfen","Teppichfasern und Polsterstoffe unterscheiden sich erheblich. Der geeignete Reinigungsumfang wird daher anhand von Material und Pflegehinweisen abgestimmt."),
  ("Regelmäßige Pflege oder einmalige Reinigung","Neben der laufenden Pflege kann eine gesonderte Reinigung stärker beanspruchter geeigneter Oberflächen vereinbart werden."),
  ("Vorab Zustand und Verschmutzung beschreiben","Fotos, Angaben zum Material und zu vorhandenen Flecken helfen bei der Einschätzung. Die Entfernung aller Flecken oder materialbedingter Verfärbungen kann nicht garantiert werden.")],
 "parkhausreinigung":[
  ("Allgemeine Reinigung zugänglicher Parkflächen","Die Reinigung erfolgt nur auf freigegebenen Flächen und nach Abstimmung der erforderlichen Zugangs- und Sicherheitsbedingungen."),
  ("Verkehrswege und Nebenbereiche","Neben geeigneten Böden können Eingangsbereiche oder Treppenflächen im Reinigungsumfang berücksichtigt werden. Spezielle Öl- oder Schadstoffreinigungen sind ausgenommen."),
  ("Auftrag vorab einschätzen","Hilfreich sind Flächengröße, Zustand der Böden, Zugangszeiten und Informationen zum Fahrzeugverkehr.")],
 "ferienwohnungsreinigung":[
  ("Reinigung zwischen Buchungen","Die Reinigung gewerblich genutzter Apartments kann passend zu Anreise- und Abreisezeiten abgestimmt werden. Terminverfügbarkeit wird individuell geklärt."),
  ("Küche, Bad und Wohnbereiche","Der vereinbarte Reinigungsplan kann die Böden, zugängliche Möbeloberflächen, die Küche und Sanitärbereiche umfassen."),
  ("Übergabe planen","Nennen Sie die Wohnfläche, Raumzahl, gewünschte Reinigungsarbeiten, Belegungswechsel und Zugangsvereinbarungen.")],
 "containerreinigung":[
  ("Mobile Büro- und Aufenthaltsräume","Die Innenreinigung von Baustellenbüros und Aufenthaltscontainern richtet sich nach Nutzung, Verschmutzung und vereinbartem Reinigungsintervall."),
  ("Sanitärcontainer und Küchenflächen","Geeignete Böden und zugängliche Oberflächen können ebenso wie die üblichen Sanitär- und Küchenbereiche in den Leistungsumfang aufgenommen werden."),
  ("Keine industrielle Containeraufbereitung","Wir konzentrieren uns auf gewöhnlich genutzte Innenräume. Nennen Sie uns Anzahl und Größe der Container, Standort und benötigte Reinigungshäufigkeit.")]
}

def extra_seo():
    result={}
    for s in EXTRA:
        name=s["seo"]
        result[s["slug"]]={
            "title":f"{name} Neu-Ulm & Ulm | Genschel Objektservice",
            "description":f"{name} in Neu-Ulm und Ulm. {s['short']} Individuell anfragen.",
            "heading":f"{name} in Neu-Ulm und Ulm",
            "content":EXTRA_COPY[s["slug"]]
        }
    return result
