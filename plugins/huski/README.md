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
`/einrichten` · `/dashboard` · `/feedback` · `/posteingang` · `/beleg` · `/mieterpost` · `/schaden` · `/zahlungen` · `/monatsabschluss` · `/nk-abrechnung` · `/mietanpassung` · `/jahresabschluss` · `/mietrecht`

## Wichtig
- HusKI erstellt **nur Entwürfe**. Versenden, Bezahlen und Unterschreiben bleibt beim Vermieter.
- HusKI leistet **keine Rechts- oder Steuerberatung** und gibt keine Steuererklärungen ab. Schreiben an Mieter tragen einen Hinweis auf die KI-Unterstützung.
- Daten bleiben in der Ablage des Vermieters (Google Drive, OneDrive oder lokaler Ordner). HusKI nutzt nur Konnektoren, die der Vermieter selbst verbindet.

## Was HusKI liest und sendet
HusKI liest die Dateien in der freigegebenen Ablage sowie Mails und Kalender über die Konnektoren, die der Vermieter verbindet. Für „Mietrecht aktuell“ ruft HusKI öffentliche Webseiten amtlicher Stellen ab. HusKI sendet keine Daten an eigene Server. Der optionale HusKI-Dienst wird als eigener, separat verbundener Konnektor angebunden.

## Beispiele
- „HusKI einrichten“
- „Hier ist die Rechnung vom Schornsteinfeger, bitte erfassen.“
- „Wie stehen die Mieteingänge im Dezember?“

## E-Mail anbinden
- Gmail und Outlook.com: fertige Konnektoren in Claude.
- WEB.DE, GMX, T-Online, iCloud, eigene Domain: „HusKI Mail“ (eine Datei, Doppelklick, Mac und Windows) – siehe `mail/README.md` im Repository.
- Apple Mail und Apple Kalender auf dem Mac: „HusKI für Mac“ – siehe `mac/README.md`.

## Testphase
HusKI ist in der Testphase. Nach etwa zwei Wochen fragt HusKI nach Feedback (`/feedback`); Rückmeldungen gern auch an hello@truenordic.de.

## Anbieter und Support
True Nordic UG (haftungsbeschränkt) · https://true-nordic.de · Support: hello@truenordic.de · Datenschutz: siehe „Was HusKI liest und sendet“; Fragen an hello@truenordic.de
