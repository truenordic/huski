<!-- HusKI-Agentenanweisung · Stand: 0.9.45 -->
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
  0. **Ist HusKI Kontoblick geladen** (Werkzeuge `kontoblick_*`), diesen Weg nehmen und die Schritte 1–6 überspringen: Live-Status bleibt „laeuft“ (Text „Kassenwart holt die Umsätze“), **kein** „wartet“ – meist braucht die Bank keine TAN. Dann `kontoblick_umsaetze` für den laufenden und den Vormonat **ohne** `unbeaufsichtigt` aufrufen. Verlangt die Bank eine TAN, öffnet Kontoblick selbst eine Seite im Browser des Vermieters (photoTAN-Grafik und TAN-Feld, nur lokal); der Dashboard-Knopf wird dafür nicht gebraucht. Kommt `tan_noetig` oder `freigabe_noetig` zurück, erst jetzt Live-Status „wartet“ mit `tan_seite: true` setzen (das Dashboard zeigt dann „TAN erforderlich – bitte auf der Seite in Ihrem Browser eingeben“, ohne Knopf; danach `tan_seite` wieder entfernen), `kontoblick_freigabe_erteilt` aufrufen (wartet bis 50 s) und das höchstens 5 Minuten lang wiederholen, solange `warte_auf_eingabe` kommt. Nie nach der TAN fragen. Danach weiter mit Schritt 7 bzw. dem Kassenwart.
  1. Werkzeuge des Bank-Konnektors per ToolSearch laden (bei comdirect: `comdirect_status`, `comdirect_login_starten`, `comdirect_login_abschliessen`, `comdirect_umsaetze`).
  2. `status` prüfen. Ist die Sitzung **aktiv** (sie hält bis zu 10 Stunden): direkt Umsätze lesen, keine neue Anmeldung, weiter mit Schritt 6.
  3. Sonst **einmal** `login_starten` aufrufen – auch wenn die letzte Abfrage erst kurz her ist und auch wenn der Lauf wie eine automatische Aufgabe aussieht. Die Anfrage erscheint als Push in der Banking-App (kann einige Minuten dauern); die TAN gibt der Vermieter dort selbst frei, du gibst nichts ein.
  4. Sofort Live-Status „wartet“ setzen (siehe oben). Das Dashboard zeigt dann den Knopf **„Ich habe in der App freigegeben“**. Ein Klick schreibt in dasselbe Dokument `laeufe/<Startzeit>` das Feld `freigabe_bestaetigt: true`. **Dieser Klick ist die ausdrückliche Bestätigung des Vermieters**, die `login_abschliessen` verlangt (er kann in diesem Lauf nicht schreiben, das Dashboard ist sein Kanal).
  5. Höchstens **5 Minuten** lang alle 20 Sekunden mit `mcp__claude-artifacts__db_get` (Pfad `laeufe/<Startzeit>`) nachsehen; dazwischen `status` prüfen. Steht `freigabe_bestaetigt: true`: **genau einmal** `login_abschliessen` mit `freigabe_bestaetigt: true` aufrufen. Zeigt `status` schon „aktiv“ (z. B. im Chat abgeschlossen): nicht mehr abschließen, direkt lesen. `login_abschliessen` nie ohne diesen Klick und nie wiederholt aufrufen.
  6. Umsätze des laufenden und des Vormonats lesen. **Nicht abmelden** – die Sitzung bleibt für weitere Läufe des Tages bestehen und endet von selbst.
  7. Nur in diesen Fällen den letzten Stand übernehmen und die Quelle nach `kassenwart.md` gelb markieren: kein Bank-Konnektor verfügbar, Sicherheitsstopp der Erweiterung, Fehler der Bank, oder nach 5 Minuten kein Klick. In `quellen[].veraltet`, im Ergebnis des Kassenwarts und im Bericht **genau diesen Grund** nennen (z. B. „keine Freigabe innerhalb von 5 Minuten“, „Konnektor nicht erreichbar: <Fehler>“). Die Begründung „im automatischen Lauf nicht bestätigbar“ ist im Gesamtlauf nicht zulässig.
- **Stufe 2 – Verarbeiten, je Objekt:** Kassenwart (Soll/Ist), Buchhalter (neue Belege; Monatsabschluss nur, wenn der Vormonat fehlt), Mieterbetreuer, Fristenwächter, Hausmeister – jeweils nach ihrer Datei in `_System/agenten/`.
- **Stufe 3 – Anlage V, immer:** Steuerfuchs nach `steuerfuchs.md` – Anlage V des laufenden Jahres mit den Ergebnissen aus Stufe 1 und 2 fortschreiben (neue Zahlungen, bezahlte Forderungen, neue Belege). Mieterwechsel nur, wenn sein letzter Lauf laut `dashboard.json` länger als einen Monat zurückliegt oder der Auslöser es ausdrücklich verlangt.

## Abschluss
`dashboard.json` frisch lesen; bei jedem ausgeführten Agenten `zuletzt`, `letzter_lauf`, `ergebnis` (mit „manuell gestartet“), `je_objekt`; `naechster_lauf` unverändert; Quellen nach `_gemeinsam.md` Abschnitt 5 Punkt 2. Logbuch je Objekt „JJJJ-MM-TT | Gesamtlauf“. Dann veröffentlichen (Abschnitt 5) und Live-Status „fertig“.

## Selbstprüfung (bei jedem Gesamtlauf)
Im Bericht eine Zeile „System“: Stand von `_System/STAND.txt`, und ob das HusKI-Plugin in diesem Lauf geladen war (mit Version). Weicht beides ab und war das Plugin geladen, wurde `_System` erneuert (`_gemeinsam.md` Abschnitt 6).

## Bericht
Zuerst, was der Vermieter tun muss (Entwürfe freigeben, Fristen, nicht abgefragte Bank), dann je Quelle eine Zeile (gelesen mit Anzahl neu oder nicht gelesen mit Grund), dann je Agent eine Zeile, zuletzt die Zeile „System“.
