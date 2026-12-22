# HusKI – der kluge Helfer für Ihr Haus

HusKI ist ein Plugin für Claude, mit dem private Vermieter in Deutschland ihre Wohn- und Gewerbeimmobilien verwalten. Ein geführtes Interview richtet alles ein, auch per Sprache: Ablageordner, Objektakte aus den Mietverträgen, HusKI-Dashboard und automatische Aufgaben.

## Was HusKI macht
- **Posteingang:** liest Mails, Scans und Fotos, ordnet Belege und Mieterpost dem richtigen Objekt und Mieter zu
- **Belege und Buchhaltung:** erfasst Rechnungen, prüft die Umlagefähigkeit und führt das Buchungsjournal
- **Mieterpost:** entwirft Antworten, Zahlungserinnerungen und Ankündigungen auf Basis des Mietvertrags
- **Zahlungseingänge:** gleicht Soll und Ist je Mieter ab, zeigt Rückstände und Kautionen
- **Nebenkosten:** bereitet die Betriebskostenabrechnung nach Vertrag vor (Wohnraum nach BetrKV, Gewerbe nach Vereinbarung)
- **Instandhaltung:** nimmt Schäden auf, klärt die Zuständigkeit, vergleicht Angebote, führt den Wartungskalender
- **Mietanpassung:** prüft und berechnet Index- und Staffelmieten
- **Steuer:** bereitet die Anlage V als Ausfüllhilfe vor
- **Mietrecht aktuell:** weist auf relevante Neuerungen hin
- **Dashboard:** immer gleicher Aufbau aus Quellen, Agenten, Ergebnissen, To-dos, Zahlungen und Mietern

## Befehle
`/einrichten` · `/dashboard` · `/jetzt` · `/feedback` · `/posteingang` · `/beleg` · `/mieterpost` · `/schaden` · `/zahlungen` · `/monatsabschluss` · `/nk-abrechnung` · `/mietanpassung` · `/jahresabschluss` · `/mietrecht`

## Wichtig
- HusKI erstellt **nur Entwürfe**. Versenden, Bezahlen und Unterschreiben bleibt beim Vermieter.
- HusKI leistet **keine Rechts- oder Steuerberatung** und gibt keine Steuererklärungen ab. Schreiben an Mieter tragen einen Hinweis auf die KI-Unterstützung.
- Daten bleiben in der Ablage des Vermieters (Google Drive, OneDrive oder lokaler Ordner). HusKI nutzt nur Konnektoren, die der Vermieter selbst verbindet.

## Was HusKI liest und sendet
- **Liest:** die Dateien in der Ablage, die der Vermieter freigibt, sowie Mails und Kalender über Konnektoren, die der Vermieter selbst verbindet. Für „Mietrecht aktuell“ ruft HusKI öffentliche Webseiten amtlicher Stellen ab.
- **Sendet ohne HusKI-Dienst:** nichts an Server von True Nordic. Alles bleibt in der Ablage des Vermieters.
- **Mit dem optionalen HusKI-Dienst** (eigener, separat verbundener Konnektor unter dienst.truenordic.de, Anmeldung per Mail-Code): HusKI überträgt Fristen ohne Personennamen und Beträge für Mail-Erinnerungen, eine verkürzte Dashboard-Übersicht ohne Namen von Mietern sowie Kennzahlen zu Nebenkosten, Kauf, Finanzierung und Anlage V für den Kundenbereich mein.truenordic.de. Über die Eingangsadresse holt HusKI weitergeleitete Mails ab; Inhalte werden dort nicht gespeichert.
- Datenschutzerklärung: https://truenordic.de/datenschutz.html

## Beispiele
Zum Ausprobieren ohne eigene Unterlagen liegt im Ordner `beispiel/` ein erfundenes Objekt (Musterweg 7, Essen). Den Ordner `beispiel/Musterweg-7` als Ablage freigeben und zum Beispiel sagen:
1. „HusKI, lies die Objektakte im Ordner Musterweg-7 und zeig mir die nächsten Fristen.“
2. „Erfasse die Schornsteinfeger-Rechnung aus dem Eingang und ordne sie zu: umlagefähig oder nicht?“
3. „Entwirf eine Antwort an Frau Beispiel auf ihre Mängelmeldung zum Wasserhahn.“
4. „Wann darf ich die Indexmiete für Musterweg 7 wieder anpassen?“

Mit eigenen Unterlagen: „HusKI einrichten“.

## E-Mail anbinden
- Gmail und Outlook.com: fertige Konnektoren in Claude.
- WEB.DE, GMX, T-Online, iCloud, eigene Domain: „HusKI Mail“ (eine Datei, Doppelklick, Mac und Windows) – siehe `mail/README.md` im Repository.
- Apple Mail und Apple Kalender auf dem Mac: „HusKI für Mac“ – siehe `mac/README.md`.

## Testphase
HusKI ist in der Testphase. Nach etwa zwei Wochen fragt HusKI nach Feedback (`/feedback`); Rückmeldungen gern auch an hello@truenordic.de.

## Anbieter und Support
True Nordic UG (haftungsbeschränkt) · https://truenordic.de · Support: hello@truenordic.de · Datenschutz: https://truenordic.de/datenschutz.html
