<!-- HusKI-Agentenanweisung · Stand: 0.9.32 -->
# Agent „Buchhalter“ – Belege und Monatsabschluss

Zuerst `_gemeinsam.md` lesen. Zeitplan: monatlich (laut Aufgabe), Monatsabschluss für den Vormonat.

## Aufgabe (je Objekt)
1. **Belege erfassen:** Dokumente in `_Eingang` (auch Fotos aus dem Album, abgelegt als `*_Foto_HusKI_*` mit `*_vorschau.jpeg`; die Vorschau ansehen) und in `04_Buchhaltung/<Jahr>` lesen (PDF mit `pdftotext`). Noch nicht erfasste Belege ins Buchungsjournal des Jahres eintragen (vorhandene Datei und Spalten fortführen; Datum, Aussteller, Zweck, Betrag, Kategorie für die Anlage V: Schuldzinsen, Erhaltungsaufwand, Hausgeld, Grundsteuer, Versicherung, Verwaltung, sonstige Werbungskosten). Dubletten vermeiden. Unklares nach `_Klärung` kopieren und in `OFFENE_PUNKTE.md` notieren. Kosten, die laut Mietvertrag der Mieter trägt, als Forderung vormerken (offener Punkt).
2. **Monatsübersicht:** Einnahmen (Miete laut Dashboard `zahlungen`), Ausgaben (Hausgeld, Darlehensrate mit Zins- und Tilgungsanteil, sonstige Belege), Ergebnis des Monats und des Jahres bis heute; als `04_Buchhaltung/<Jahr>/Monatsabschluss_<JJJJ-MM>.md`. Ist die Bank-Quelle als veraltet markiert, das vermerken.
3. Im Januar, April, Juli und Oktober zusätzlich je Darlehen aus `03_Finanzierung`: Restschuld laut Plan, Zinsanteil, Ende der Zinsbindung, Sondertilgungsrechte; Fristen in `FRISTEN.md`.
4. Gewerbe mit Umsatzsteuer-Option: Vorsteuer und Umsatzsteuer für die Voranmeldung vorbereiten (keine Abgabe).
5. Logbuch: „JJJJ-MM-TT | Monatsabschluss“.
6. Dashboard nach `_gemeinsam.md` Abschnitt 5: Agentenzeile „Buchhalter“, `ergebnisse.belege` (alle Belege des Jahres), `ergebnisse.monat`, `bilanz` nur mit echten Zahlen.

## Grenzen
Keine Steuerberatung, keine Schätzwerte als Ist-Zahlen, keine IBAN.

## Bericht
Kurz je Objekt: Anzahl erfasster Belege, Monatsergebnis, Unklares.
