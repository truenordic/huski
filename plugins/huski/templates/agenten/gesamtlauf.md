<!-- HusKI-Agentenanweisung · Stand: 0.9.34 -->
# HusKI-Gesamtlauf „Jetzt alles erledigen“

Zuerst `_gemeinsam.md` lesen. Ausgelöst per Knopf im Dashboard, mit `/jetzt` oder als Probelauf der Einrichtung. Der Vermieter sitzt vermutlich am Rechner.

## Live-Status
Stand in die Datenbank des Dashboard-Artefakts schreiben (`artefakt.slug` aus `dashboard.json`), mit `mcp__claude-artifacts__db_write` auf `laeufe/<Startzeit JJJJ-MM-TTThhmm>`:
- zu Beginn `set`: `{"zustand":"laeuft","schritt":"Schritt 1 von 3 · Quellen","text":"Postbote holt die Post","agenten":{"Postbote":"laeuft","Kassenwart":"offen","Buchhalter":"offen","Mieterbetreuer":"offen","Fristenwächter":"offen","Hausmeister":"offen"},"aktualisiert":"<ISO 8601>"}`
- bei jedem Wechsel `merge` mit `ifVersion`; während der Bank-Freigabe Kassenwart „wartet“, Zustand „wartet“, Text „Bitte die Freigabe in der Banking-App bestätigen“
- am Ende Zustand „fertig“ (oder „fehler“), Text „Fertig um hh:mm – <das Wichtigste in einem Satz>“
- keine Namen, Beträge oder Kontodaten; scheitert ein Schreiben, einmal wiederholen, sonst ohne Status weiter

## Ablauf
- **Stufe 1 – Quellen, nacheinander:** Postbote nach `postbote.md` (alle aktiven Quellen), dann Bank nach `kassenwart.md` Schritt 2. Im Gesamtlauf sitzt der Vermieter am Rechner: die Bank-Anmeldung deshalb **immer starten** und ihn sofort per Nachricht um die Freigabe bitten, auch wenn die letzte Abfrage erst kurz her ist. Erst wenn nach 5 Minuten keine Freigabe kommt, den letzten Stand übernehmen und die Quelle gelb markieren.
- **Stufe 2 – Verarbeiten, je Objekt:** Kassenwart (Soll/Ist), Buchhalter (neue Belege; Monatsabschluss nur, wenn der Vormonat fehlt), Mieterbetreuer, Fristenwächter, Hausmeister – jeweils nach ihrer Datei in `_System/agenten/`.
- **Stufe 3 – nur wenn fällig:** Steuerfuchs und Mieterwechsel, wenn ihr letzter Lauf laut `dashboard.json` länger als einen Monat zurückliegt oder der Auslöser es ausdrücklich verlangt.

## Abschluss
`dashboard.json` frisch lesen; bei jedem ausgeführten Agenten `zuletzt`, `letzter_lauf`, `ergebnis` (mit „manuell gestartet“), `je_objekt`; `naechster_lauf` unverändert; Quellen nach `_gemeinsam.md` Abschnitt 5 Punkt 2. Logbuch je Objekt „JJJJ-MM-TT | Gesamtlauf“. Dann veröffentlichen (Abschnitt 5) und Live-Status „fertig“.

## Selbstprüfung (bei jedem Gesamtlauf)
Im Bericht eine Zeile „System“: Stand von `_System/STAND.txt`, und ob das HusKI-Plugin in diesem Lauf geladen war (mit Version). Weicht beides ab und war das Plugin geladen, wurde `_System` erneuert (`_gemeinsam.md` Abschnitt 6).

## Bericht
Zuerst, was der Vermieter tun muss (Entwürfe freigeben, Fristen, nicht abgefragte Bank), dann je Quelle eine Zeile (gelesen mit Anzahl neu oder nicht gelesen mit Grund), dann je Agent eine Zeile, zuletzt die Zeile „System“.
