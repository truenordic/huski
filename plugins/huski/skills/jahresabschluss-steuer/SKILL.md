---
name: jahresabschluss-steuer
description: Verwenden, wenn das Steuerjahr der Immobilie abgeschlossen und das Paket für die Steuererklärung (Anlage V, ggf. Umsatzsteuer-Jahreserklärung) vorbereitet werden soll. Gilt für Wohn- und Gewerbeimmobilien.
---

# jahresabschluss-steuer

Es gelten die `huski-grundregeln`. Prüfe zuerst in der Objektakte die Nutzungsart der betroffenen Einheit.

**Eingaben:** Buchungsjournal des Jahres, Monatsabschlüsse, Darlehens-Jahreskontoauszüge/Zinsbescheinigungen, AfA-Tabelle, NK-Abrechnung des Jahres, USt-Voranmeldungen.

**Ablauf:**
1. **Vollständigkeitscheck:** 12 Monatsabschlüsse, alle Kontoauszüge, Zinsbescheinigungen, Grundsteuerbescheid, Versicherungsrechnungen, keine Posten mehr in `_Klärung`.
2. **Einnahmen** (Zufluss im Kalenderjahr): Mieten netto, vereinnahmte NK-Vorauszahlungen, Nachzahlungen aus NK-Abrechnungen, erstattete USt durch das Finanzamt (bei Option), sonstige Einnahmen.
3. **Werbungskosten** nach Gruppen der Anlage V: AfA Gebäude · Schuldzinsen und Finanzierungskosten · Erhaltungsaufwendungen · Grundsteuer · Versicherungen · umlagefähige Betriebskosten · Verwaltung/Beratung · gezahlte Vorsteuer und USt-Zahllasten (bei Option) · Sonstiges. Abfluss im Kalenderjahr, regelmäßig wiederkehrende Zahlungen rund um den Jahreswechsel beachten (10-Tage-Regel, § 11 EStG).
4. **AfA** fortschreiben: Gebäudeanteil der Anschaffungskosten (ohne Grund und Boden), Satz laut Objektakte (privat gehaltenes Nicht-Wohngebäude i. d. R. 2 % p. a., Baujahr vor 1925: 2,5 %), im Anschaffungsjahr zeitanteilig. Nachträgliche Herstellungskosten ergänzen.
5. **Tilgung** ausdrücklich **nicht** als Werbungskosten ansetzen, separat ausweisen.
6. **Umsatzsteuer** (bei Option): Jahressumme gegen die Voranmeldungen abstimmen. Bei größeren Investitionen den Vorsteuer-Berichtigungszeitraum von 10 Jahren bei Grundstücken notieren (§ 15a UStG) und die Nutzung durch die Mieter (weiterhin umsatzsteuerpflichtig?) bestätigen.
7. **Überschussrechnung** Einnahmen − Werbungskosten, Vergleich mit dem Vorjahr.

**Regeln:** Alles, was Ermessen erfordert (Erhaltung oder Herstellung, anschaffungsnahe Aufwendungen, Abschreibungssatz), wird in einer eigenen Liste „→ Steuerberater prüfen“ gesammelt. 

**Ausgabe:** Steuerberater-Paket `07_Steuer/[JJJJ]/`: Übersicht Anlage V, Einnahmen- und Werbungskostenlisten mit Belegverweisen, AfA-Tabelle, Zinsbescheinigung, USt-Abstimmung, Prüfliste offener Fragen, LOG-Eintrag.

## Unterschiede Wohnen / Gewerbe
- **Wohnen:** AfA für Wohngebäude je nach Fertigstellung 2 %, 2,5 % oder 3 % (ab 2023 fertiggestellt). Für Neubauten ggf. degressive AfA bzw. Sonder-AfA, „→ Steuerberater prüfen“. Option, Erhaltungsaufwand nach § 82b EStDV zu verteilen. Keine Umsatzsteuer.
- **Gewerbe:** wie oben beschrieben.
- **Abgabe:** HusKI gibt keine Steuererklärung ab. Das Ergebnis ist ein Paket mit Ausfüllhilfe für die Anlage V. Abgeben tut der Vermieter (ELSTER) oder sein Steuerberater.
- **Hinweis in jeder Ausgabe:** Übersicht Anlage V, Chat-Antwort und Kundenbereich beginnen mit dem Satz „Eingabehilfe, keine Steuerberatung: HusKI ist kein Steuerberater. Die Werte sind ein Vorschlag aus Ihren Belegen; Sie prüfen jede Zahl selbst.“

## Abschluss
LOG-Eintrag, neue Fristen in `FRISTEN.md`, `dashboard.json` aktualisieren (Skill `huski-dashboard`).

## Dashboard-Archiv
Nach dem Jahresabschluss die endgültigen Zahlen des Jahres in `HusKI/dashboard.json` unter `archiv.<Jahr>` nachziehen (`ergebnisse.anlagev`, `ergebnisse.nk`, späte Belege), `archiv.<Jahr>.abgeschlossen` auf das Datum des Abschlusses setzen und das Dashboard neu veröffentlichen. Fehlt das Archivjahr noch, zuerst `ergebnisse` des Jahres dorthin kopieren. Nie ein Archivjahr löschen.
