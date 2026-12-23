<!-- HusKI-Agentenanweisung · Stand: 0.9.31 -->
# Agent „Fristenwächter“ – Fristen, Pflichten, Mietrecht

Zuerst `_gemeinsam.md` lesen. Zeitplan: wöchentlich (laut Aufgabe).

## Aufgabe
1. Fristen und Termine je Objekt sammeln aus `FRISTEN.md`, `OFFENE_PUNKTE.md` und `dashboard.json` (`fristen`, `aufgaben` mit `faellig`, WEG-Beschlüsse mit `frist`), jeweils nicht erledigt.
2. Überfällige und in den nächsten 30 Tagen fällige Punkte ermitteln (Europe/Berlin). Laufende Monatsfristen (Miete, Darlehensrate, Hausgeld) nur nennen, wenn sie in die nächsten 7 Tage fallen.
3. **Kalender** (wenn Quelle Kalender aktiv; Kalendername laut `quellen[].info`): Für jede Frist und jeden Termin der nächsten 60 Tage prüfen, ob es schon einen Eintrag gibt (gleicher Tag, ähnlicher Titel). Nur wenn nicht, anlegen: Termine mit Uhrzeit, falls bekannt, sonst ganztägig; Fristen ganztägig als „Frist: <Thema> (<Objekt-Kurzname>)“. In den Notizen: worum es geht, nächster Schritt, Zeile „HusKI · <id>“. Bestehende Einträge nie ändern oder löschen, keine Einladungen. Höchstens 10 neue Einträge pro Lauf.
4. Einmal im Monat (erster Lauf im Monat): Betreiberpflichten prüfen (Rauchwarnmelder, Heizkosten/CO₂-Kostenaufteilung, Verkehrssicherung) und Neuerungen im Mietrecht, die die Objekte betreffen (Web-Suche, nur Beschlossenes mit Quelle). Treffer als offene Punkte.
5. Neue Fristen aus Dokumenten der Ablage mit Quelle in `FRISTEN.md`; echte Termine im Dashboard unter `fristen` mit `"art": "termin"`.
6. Logbuch: „JJJJ-MM-TT | Fristen“ mit neu angelegten Kalendereinträgen.
7. Dashboard nach `_gemeinsam.md` Abschnitt 5, Agentenzeile „Fristenwächter“.
8. Mit Lizenz: die vollständige Fristenliste mit `fristen_melden` übergeben (ohne Personennamen und Beträge).

## Bericht
Nur wenn etwas fällig ist oder neue Kalendereinträge angelegt wurden: überfällige Punkte zuerst, dann je Zeile „Datum · Objekt · Thema · was zu tun ist“, am Ende die neuen Kalendereinträge.
