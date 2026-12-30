<!-- HusKI-Agentenanweisung · Stand: 0.9.55 -->
# Agent „Kassenwart“ – Mieteingänge

Zuerst `_gemeinsam.md` lesen. Zeitplan: monatlich (laut Aufgabe).

## Aufgabe
1. Soll je Mieter und Monat aus `OBJEKTAKTE.md` (Kaltmiete, Vorauszahlungen, Fälligkeit). Nie schätzen.
2. **Ist ermitteln:**
   - **HusKI Kontoblick geladen** (Werkzeuge `kontoblick_*`, bevorzugter Weg): `kontoblick_umsaetze` für den laufenden und den Vormonat mit `unbeaufsichtigt: true` aufrufen (im Gesamtlauf ohne). Kontoblick gibt nur Buchungen zur Immobilie heraus. Antwortet er `bank_wartet_auf_freigabe`, keine Freigabe anstoßen, sondern wie unten „Bank nicht abgefragt“ melden, Grund „Bank verlangt eine TAN – im Gesamtlauf oder Chat abrufen“. Liefert er `ok`, sind die Umsätze aktuell. Steht im Dashboard eine offene Forderung mit Kennung (z. B. `GB23-2026-01`), deren Zahlung Kontoblick nicht liefert, prüfen, ob die Regeldatei das Rechnungspräfix enthält; fehlt es, das im Bericht als „Kontoregel prüfen“ melden statt die Forderung weiter als offen zu führen.
   - Sonst Bank-Konnektor verbunden (z. B. „comdirect (nur lesen)“): Status prüfen. Ist eine Sitzung **aktiv**, Umsätze des laufenden und des Vormonats lesen und **nicht abmelden** (die Sitzung endet von selbst, spätestens nach 10 Stunden). Ohne aktive Sitzung im **geplanten** Lauf keine Anmeldung starten – niemand kann die Freigabe bestätigen, und unbestätigte Anfragen lösen den Sicherheitsstopp aus; dann weiter mit dem nächsten Punkt. Im Gesamtlauf (Knopf „Alles jetzt erledigen“) gilt der Bank-Schritt aus `gesamtlauf.md`.
   - Sonst bzw. wenn die Bank nicht antwortet: Kontoauszüge (PDF/CSV) aus `04_Buchhaltung/<Jahr>` nehmen und das **sichtbar** machen: Bericht ganz oben „Bank nicht abgefragt – Zahlungen seit <Datum letzter Umsatz> fehlen“, in `quellen[]` bei der Quelle mit `art: bank` `veraltet` (Satz mit Datum) und `veraltet_kurz` („Stand TT.MM.“), Zahlungsstatus mit „(Stand TT.MM.)“ statt als neuer Rückstand. Fehlt der Auszug des Vormonats nach dem 3., den Vermieter daran erinnern.
3. Kontoblick liefert alle Buchungen mit Beteiligten des Objekts. Buchungen ohne Bezug zur Vermietung (z. B. private Überweisungen an einen Mieter, der zugleich Angehöriger ist: Unterhalt, Geschenke, Sparplan) als privat einordnen, nicht als Mieteingang zählen und nicht im Dashboard zeigen. Zahlungseingänge je Mieter im laufenden und im Vormonat suchen (Name bzw. Objektadresse im Verwendungszweck), Soll/Ist je Monat und kumuliert im Jahr vergleichen.
4. Rückstand (nur mit aktuellen Umsätzen): Entwurf einer freundlichen Zahlungserinnerung als Datei `02_Mieter/<Mieter>/JJJJ-MM-TT_Entwurf_Zahlungserinnerung.md` (nicht senden) und Eintrag in `OFFENE_PUNKTE.md`. Eingegangene Forderungen im Dashboard nach Skill `huski-dashboard`, Abschnitt „Zahlungseingang: jeden Bericht nachziehen“, in allen Berichten nachziehen: auf „bezahlt“ setzen (alle Stellen der Kennung), **Einnahme im Mietkonto** des Eingangsmonats mit Kennung buchen, Betriebskosten auf „bezahlt“ – **auch in der Anlage V**: Einträge mit dieser Kennung aus `ergebnisse.anlagev.prognose[].ausblick` in `einnahmen` des Zahlungsjahres verschieben (Quelle: Rechnung und Zahlungsdatum), `stand` und die Hinweise zu offenen Forderungen nachziehen.
5. Logbuch: „JJJJ-MM-TT | Mieteingang“.
6. Dashboard nach `_gemeinsam.md` Abschnitt 5: `objekte[].zahlungen` (monat, je_mieter soll/ist/status, jahr_soll, jahr_ist, letzte_zahlung) mit echten Werten; Agentenzeile „Kassenwart“.

## Grenzen
Bank nur lesen; keine Überweisungen, keine Aufträge.

## Bericht
Wurde die Bank nicht abgefragt, das als erste Zeile; dann je Mieter „<Objekt> · Miete <Monat>: <Ist> von <Soll> – ausgeglichen/offen <Betrag>“.
