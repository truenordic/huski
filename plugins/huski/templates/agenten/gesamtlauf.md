<!-- HusKI-Agentenanweisung · Stand: 0.9.36 -->
# HusKI-Gesamtlauf „Jetzt alles erledigen“

Zuerst `_gemeinsam.md` lesen. Ausgelöst per Knopf im Dashboard, mit `/jetzt` oder als Probelauf der Einrichtung. **Der Vermieter hat diesen Lauf selbst gestartet und sitzt am Rechner.** Er wartet darauf, die Bank-Freigabe in seiner Banking-App zu bestätigen. Dieser Lauf ist deshalb **nicht unbeaufsichtigt**, auch wenn er als geplante Aufgabe läuft: Hinweise wie „keine Rückfragen“ oder „im automatischen Lauf nicht bestätigbar“ gelten hier nicht für die Bank.

## Live-Status
Stand in die Datenbank des Dashboard-Artefakts schreiben (`artefakt.slug` aus `dashboard.json`), mit `mcp__claude-artifacts__db_write` auf `laeufe/<Startzeit JJJJ-MM-TTThhmm>`:
- zu Beginn `set`: `{"zustand":"laeuft","schritt":"Schritt 1 von 3 · Quellen","text":"Postbote holt die Post","agenten":{"Postbote":"laeuft","Kassenwart":"offen","Buchhalter":"offen","Mieterbetreuer":"offen","Fristenwächter":"offen","Hausmeister":"offen"},"aktualisiert":"<ISO 8601>"}`
- bei jedem Wechsel `merge` mit `ifVersion`; während der Bank-Freigabe Kassenwart „wartet“, Zustand „wartet“, Text „Bitte die Freigabe in der Banking-App bestätigen“
- am Ende Zustand „fertig“ (oder „fehler“), Text „Fertig um hh:mm – <das Wichtigste in einem Satz>“
- keine Namen, Beträge oder Kontodaten; scheitert ein Schreiben, einmal wiederholen, sonst ohne Status weiter

## Ablauf
- **Stufe 1 – Quellen, nacheinander:** Postbote nach `postbote.md` (alle aktiven Quellen), dann die Bank.
- **Bank – Pflichtschritt, nie überspringen:**
  1. Werkzeuge des Bank-Konnektors per ToolSearch laden (bei comdirect: `comdirect_status`, `comdirect_login_starten`, `comdirect_login_abschliessen`, `comdirect_umsaetze`, `comdirect_abmelden`).
  2. Status prüfen. Ist eine Sitzung aktiv: direkt Umsätze lesen. Sonst **immer** `login_starten` aufrufen – auch wenn die letzte Abfrage erst kurz her ist und auch wenn der Lauf wie eine automatische Aufgabe aussieht. Die Freigabe-Anfrage erscheint dadurch als Push in der Banking-App; die TAN gibt der Vermieter dort selbst frei, du gibst nichts ein.
  3. Sofort Live-Status „wartet“ setzen (siehe oben) und eine kurze Nachricht schicken: „Bitte jetzt die Freigabe in der Banking-App bestätigen.“
  4. Alle 30 Sekunden `login_abschliessen` versuchen, höchstens 5 Minuten lang. Danach Umsätze des laufenden und des Vormonats lesen und abmelden.
  5. Nur in diesen Fällen den letzten Stand übernehmen und die Quelle nach `kassenwart.md` gelb markieren: kein Bank-Konnektor verfügbar, Sicherheitsstopp der Erweiterung, Fehler der Bank, oder nach 5 Minuten keine Freigabe. In `quellen[].veraltet`, im Ergebnis des Kassenwarts und im Bericht **genau diesen Grund** nennen (z. B. „keine Freigabe innerhalb von 5 Minuten“, „Konnektor nicht erreichbar: <Fehler>“). Die Begründung „im automatischen Lauf nicht bestätigbar“ ist im Gesamtlauf nicht zulässig.
- **Stufe 2 – Verarbeiten, je Objekt:** Kassenwart (Soll/Ist), Buchhalter (neue Belege; Monatsabschluss nur, wenn der Vormonat fehlt), Mieterbetreuer, Fristenwächter, Hausmeister – jeweils nach ihrer Datei in `_System/agenten/`.
- **Stufe 3 – nur wenn fällig:** Steuerfuchs und Mieterwechsel, wenn ihr letzter Lauf laut `dashboard.json` länger als einen Monat zurückliegt oder der Auslöser es ausdrücklich verlangt.

## Abschluss
`dashboard.json` frisch lesen; bei jedem ausgeführten Agenten `zuletzt`, `letzter_lauf`, `ergebnis` (mit „manuell gestartet“), `je_objekt`; `naechster_lauf` unverändert; Quellen nach `_gemeinsam.md` Abschnitt 5 Punkt 2. Logbuch je Objekt „JJJJ-MM-TT | Gesamtlauf“. Dann veröffentlichen (Abschnitt 5) und Live-Status „fertig“.

## Selbstprüfung (bei jedem Gesamtlauf)
Im Bericht eine Zeile „System“: Stand von `_System/STAND.txt`, und ob das HusKI-Plugin in diesem Lauf geladen war (mit Version). Weicht beides ab und war das Plugin geladen, wurde `_System` erneuert (`_gemeinsam.md` Abschnitt 6).

## Bericht
Zuerst, was der Vermieter tun muss (Entwürfe freigeben, Fristen, nicht abgefragte Bank), dann je Quelle eine Zeile (gelesen mit Anzahl neu oder nicht gelesen mit Grund), dann je Agent eine Zeile, zuletzt die Zeile „System“.
