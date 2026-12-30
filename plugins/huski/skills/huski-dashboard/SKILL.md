---
name: huski-dashboard
description: Erstellt und aktualisiert das HusKI-Dashboard eines Vermieters – ein Dashboard für alle Objekte, im Corporate Design von True Nordic, mit Auswahl nach Objekt und Mietvertrag, animiertem Fluss Quellen → Agenten → Ergebnisse und Aufriss je Ergebnis. Verwenden bei „Dashboard“, „Wie steht es?“, „Übersicht“ und am Ende jeder HusKI-Aufgabe.
---

# HusKI-Dashboard

Das Dashboard sieht bei jedem Vermieter **gleich aus** und zeigt **alle Objekte** in einer Ansicht. Inhalt und Darstellung sind getrennt:
- **Daten:** `HusKI/dashboard.json` (eine Datei für alle Objekte, im Wurzelordner der Ablage). Jede HusKI-Aufgabe aktualisiert sie, siehe Grundregeln, Abschnitt 5.
- **Vorlage immer frisch aus dem Plugin:** Lies bei **jeder** Aktualisierung `templates/dashboard-vorlage.md` (HTML im Codeblock) direkt aus dem installierten HusKI-Plugin (Plugin-Ordner, z. B. `${CLAUDE_PLUGIN_ROOT}/templates/dashboard-vorlage.md`). **Nie** die gespeicherte `HusKI/dashboard.html` oder das bestehende Artefakt als Grundlage nehmen – sonst bleiben Verbesserungen aus Plugin-Updates unsichtbar. Die Vorlage trägt ihre Version im Tag `<meta name="huski-vorlage">`; weicht sie von der im Artefakt ab, sag dem Vermieter kurz: „Neues Dashboard-Design (Version …) übernommen.“
- **Neue Felder nachziehen:** Kennt die neue Vorlage Felder, die in `dashboard.json` noch fehlen (z. B. `jahr_soll`, `letzte_zahlung`, `nk.laufend`, `anlagev.prognose`, `beschreibung`/`warum`/`quelle`/`naechster_schritt` bei offenen Punkten), ergänze sie aus den Unterlagen der Ablage (Kontoauszüge, Wirtschaftsplan, Darlehenskonto, Mietvertrag, Belege). Fehlt eine Unterlage, frag gezielt danach statt zu schätzen.
- **Darstellung:** die feste Vorlage `templates/dashboard-vorlage.md` (HTML im Codeblock) aus diesem Plugin. **Nur den JSON-Inhalt im Block `<script id="data">` ersetzen**, nichts an Aufbau, CSS oder Skript ändern. Ergebnis als `HusKI/dashboard.html` speichern und als Seite (Artefakt) veröffentlichen. **Immer dasselbe Artefakt aktualisieren**, nie ein neues anlegen: Slug und Link beim ersten Veröffentlichen in `HusKI/dashboard.json` unter `artefakt` (`slug`, `url`) speichern und bei jeder Aktualisierung wiederverwenden. So bleibt das Lesezeichen des Vermieters gültig. **„Frag HusKI“ im Dashboard (ab Vorlage 0.9.12):** Das Chatfenster beantwortet getippte Fragen direkt auf der Seite aus den Dashboard-Daten, ohne Weiterleitung und ohne Sprachfunktion (für Gespräche per Sprache ist der Claude-Chat da). Dafür braucht das Artefakt die Fähigkeit `sample`: beim ersten Veröffentlichen bzw. einmalig bei bestehenden Dashboards mit `declare_capabilities` und `{"sample":{}}` erklären. Fehlt sie, fällt das Fenster von selbst auf „In Claude fragen“ zurück. Wenn der HusKI-Dienst verbunden ist, stattdessen dessen Dashboard-Ansicht.

## Datenmodell `dashboard.json`
Das Beispiel in `templates/dashboard-vorlage.md` (HTML im Codeblock) ist die verbindliche Referenz. Kurzform:
- `stand`, `vermieter` (Vorname für die Begrüßung)
- `dashboard_status` (wird nur von den Läufen gepflegt, siehe „Automatisch veröffentlichen“): `veraltet` true|false, `veroeffentlicht` (JJJJ-MM-TTThh:mm) bzw. `seit` und `grund`
- `objekte[]`: `id`, `kurzname`, `ort`, `nutzung` (Wohnen|Eigentumswohnung|Gewerbe|gemischt; keine Abkürzungen wie ETW), `einheiten`,
  `mieter[]` (`id`, `name`, `einheit`, `miete`, `nk`, `beginn`, `ende`, `naechste_anpassung`),
  `zahlungen` (`monat`, `je_mieter[]`: `mieter`, `soll`, `ist`, `status` bezahlt|teilweise|offen),
  `aufgaben[]` (`titel`, `faellig`, `status` offen|wartet|erledigt, `prioritaet` hoch|normal, optional `mieter`, `agent`),
  `fristen[]` (`titel`, `datum`, optional `mieter`), `neue_belege`,
  `beteiligte[]` (`rolle`, `name`, `zuletzt`), optional `weg` (`verwaltung`, `letzte_versammlung`, `protokoll`, `beschluesse[]`: `top`, `titel`, `zustaendig`, `frist`, `status`)
- Aufgaben tragen `zustaendig`: `ich` | `verwaltung` | `handwerker` | `mieter`. Offene Punkte werden getrennt nach „Bei Ihnen“ und „Wartet auf andere“ gezeigt.
- `quellen[]`: `name`, `art` (mail|foto|ordner|bank|kalender); E-Mail und Fotos & Scans sind immer getrennte Quellen, `status` **aktiv|ausstehend** (aktiv erst nach erfolgreichem Testabruf), `info` (Weg und welcher Agent die Quelle nutzt; bei „ausstehend“ der nächste Schritt). Mail, Kalender, Fotos und Konto sind Pflichtquellen und stehen immer im Dashboard. Optional `veraltet` (ein Satz) und `veraltet_kurz` (2–3 Wörter, z. B. „Stand 22.12.“), wenn eine aktive Quelle im letzten Lauf nicht gelesen werden konnte; das Dashboard zeigt sie dann gelb (ab Vorlage 0.9.30)
- `agenten[]`: `name` (Funktion, z. B. Postbote; keine Vornamen), `icon` (post|buch|kasse|frist|werkzeug|dialog|schluessel|steuer); immer **acht** Agenten in fester Reihenfolge: Postbote, Buchhalter, Kassenwart, Fristenwächter, Hausmeister, Mieterbetreuer, Mieterwechsel, Steuerfuchs; `je_objekt{ <objekt-id>: { zuletzt, ergebnis } }` (Statuszeile je Objekt; die Gesamtzeile `zuletzt`/`ergebnis` gilt für „Alle Objekte“), `braucht_computer` (true, wenn der Agent auf lokale Dateien oder Apps des Computers zugreift), `zuletzt` (lesbar, z. B. „vor 12 Min.“), `zeitplan` (lesbar mit Uhrzeit, z. B. „täglich um 7:40 Uhr“ – aus der geplanten Aufgabe übernehmen), `naechster_lauf` (JJJJ-MM-TTThh:mm), `rolle`, `aufgaben[]` (2–3 Routinesätze), `rhythmus`, `status` aktiv|geplant|bereit (nach der Einrichtung sind alle acht „aktiv“; „bereit“ nur, wenn geplante Aufgaben nicht verfügbar sind oder der Vermieter einen Agenten ausgeschaltet hat), `letzter_lauf`, `ergebnis`, `quellen[]` (Namen), `liefert[]` (Ergebnis-Schlüssel)
- `bilanz`: `zeitraum`, `je_objekt{ <objekt-id>: { dokumente, buchungen, entwuerfe, minuten_gespart } }` – je Objekt getrennt aus `LOG.md` gezählt, damit sich die Bilanz mit der Objektauswahl mitfiltert; (vorsichtig geschätzt: ca. 3 Min. je Dokument, 2 je Buchung, 10 je Entwurf; nie übertreiben)
- `protokoll[]`: die letzten 5–10 echten Aktionen: `zeit`, `agent` (Funktionsname), `objekt`, optional `mieter`, `text` (ein Satz, was getan wurde)
- `ergebnisse{}` mit festen Schlüsseln `entwuerfe`, `belege`, `monat`, `instand`, `nk`, `anlagev`; je `name` (mit Zeitraum, z. B. „Belege Dezember“), `unter`, `eintraege[]` mit `objekt`, optional `mieter`, und den Feldern aus dem Beispiel (z. B. `betrag`/`kostenart` bei Belegen, `kosten`/`voraus` bei Nebenkosten, `einnahmen`/`posten` bei Anlage V)

- Optional bei jedem Eintrag, der zu einem Vorgang gehört: `vorgang` (Kennung, siehe „Vorgänge: eine Kennung, alle Stellen“). Bei `anlagev.prognose[].ausblick` steht die Kennung als viertes Element: `["Erstattung Strom/Gas", 412.3, "Rechnung L5-2026-01 – Einnahme im Jahr der Zahlung", "L5-2026-01"]`.

Regeln: **Jede Zahl im Dashboard muss sich auf das gewählte Objekt reduzieren lassen.** Jeder Eintrag trägt `objekt` (und `mieter`, wenn er einen Mietvertrag betrifft), damit die Auswahl filtern kann. Keine Konto-, Ausweis- oder Steuernummern. Beträge als Zahl in Euro.

## Vorgänge: eine Kennung, alle Stellen
Ein Vorgang erscheint oft mehrfach: als offener Punkt (`aufgaben`), in der Korrespondenz (`ergebnisse.entwuerfe`), als Forderung im Mietkonto (`ergebnisse.monat[].forderungen`), bei den Betriebskosten (`nk.laufend`) und im Ausblick der Anlage V. Damit nichts auseinanderläuft:
- **Kennung vergeben:** Jeder Eintrag zu einem Vorgang bekommt das Feld `vorgang`. Bei Rechnungen an Mieter ist die Kennung die Rechnungsnummer (z. B. `L5-2026-01`; Objektkürzel, Jahr, laufende Nummer). Für andere Vorgänge eine kurze, sprechende Kennung (z. B. `gb23-fernwaerme-2027`). Betrifft ein Eintrag mehrere Vorgänge, eine Liste: `"vorgang": ["L5-2026-01", "L5-2026-02"]`.
- **Rechnungsnummer im Titel:** Nennt ein Titel eine Rechnungsnummer, muss der Eintrag auch die passende Kennung tragen. Den Betrag im Titel (z. B. „(1.512,66 €)“) nur nennen, wenn er die Gesamtsumme des Vorgangs ist.
- **Änderung = alle Stellen:** Wird ein Vorgang geändert (aufgeteilt, Betrag korrigiert, versendet, bezahlt, erledigt), alle Einträge mit dieser Kennung suchen und jeden nachziehen: Titel, Betrag, Status, Kontext-Satz. Wird ein Vorgang aufgeteilt (z. B. eine Rechnung in zwei), bekommt jeder Teil eine eigene Kennung, und der alte Eintrag wird überall ersetzt, nicht ergänzt.
- **Status überall gleich:** Korrespondenz „Entwurf“ gehört zu Forderung `offen`, „von Ihnen versendet“ zu `gestellt`, Zahlungseingang zu `bezahlt` (dann auch den offenen Punkt auf `erledigt`).
- **Übergang:** Fehlen in einer bestehenden `dashboard.json` noch Kennungen, ergänze sie beim nächsten Lauf an allen Stellen des Vorgangs.

## Zahlungseingang: jeden Bericht nachziehen
Das Dashboard hat genau diese Berichte, die eine Zahlung zeigen. Geht Geld zu einer Forderung ein, werden **alle** in derselben Runde nachgezogen, nie nur der Status:
1. **Mietkonto:** Forderung auf `bezahlt` **und** im Monat des Zahlungseingangs (Buchungstag) je Position eine Einnahme in `posten` mit der Kennung als viertem Element: `["Vorauszahlung Familie Berg", 1380, "ein", "L5-2026-01"]`. Gleichen Titel wie die laufenden Zahlungen verwenden, damit „Ganzes Jahr“ sie in einer Zeile zusammenfasst.
2. **Anlage V:** Einträge mit der Kennung aus `ausblick` in `einnahmen` des Zahlungsjahres verschieben (Kennung als viertes Element, Quelle mit Zahlungsdatum).
3. **Betriebskosten:** `forderung_status` auf `bezahlt` (das Dashboard zeigt dann „Per Rechnung nachgezahlt“ und zählt den Betrag zu „Gezahlt bis heute“).
4. **Korrespondenz** und **offene Punkte** der Kennung auf erledigt, Protokoll-Eintrag.
5. **Mein HusKI:** nach dem Veröffentlichen `dashboard_veroeffentlichen` und `nebenkosten_melden` (siehe unten).
Die Prüfung meldet einen Fehler, wenn einer dieser Berichte fehlt oder einen anderen Betrag zeigt.

## Prüfen vor dem Veröffentlichen
Vor **jeder** Veröffentlichung prüfst du `HusKI/dashboard.json` selbst nach dieser Liste:
1. Alle Kennungen (`vorgang`) sammeln und je Kennung alle Stellen suchen: `aufgaben`, `ergebnisse.entwuerfe`, `ergebnisse.monat[].forderungen`, `nk.laufend`, Ausblick der Anlage V.
2. **Titel:** Nennt ein Titel eine Rechnungsnummer, muss der Eintrag die passende Kennung tragen.
3. **Status:** Korrespondenz „Entwurf“ gehört zu Forderung `offen`, „von Ihnen versendet“ zu `gestellt`, Zahlungseingang zu `bezahlt` und erledigtem offenen Punkt.
4. **Beträge:** Forderungen, Ausblick der Anlage V und ein Betrag im Titel stimmen je Vorgang auf den Cent überein.
- **Fehler** (Punkt 2–4 verletzt): nicht veröffentlichen. Alle Stellen nachziehen und erneut prüfen. Lässt sich ein Fehler nicht aus den Unterlagen klären, veröffentliche nicht und frag den Vermieter gezielt.
- **Hinweise:** kein Hindernis, aber prüfen (z. B. Vorgang steht nur an einer Stelle).
5. **Fertige Seite:** Nach dem Bauen prüfen, dass das Skript der Seite fehlerfrei startet, sonst bleibt das Dashboard leer. Wenn Python und Node.js verfügbar sind: `python3 scripts/dashboard_check.py HusKI/dashboard.json --html HusKI/dashboard.html` (Skript aus dem Plugin-Ordner). Sonst die Seite einmal öffnen und nachsehen, dass Inhalte erscheinen. Meldet die Prüfung einen Syntaxfehler: nicht veröffentlichen, sondern True Nordic per `/feedback` informieren.

## Automatisch veröffentlichen
Das Dashboard wird nicht erst auf Zuruf neu gebaut. **Jeder Lauf** – geplante Aufgabe eines Agenten oder Arbeit im Chat – veröffentlicht es am Ende selbst, wenn er `dashboard.json` geändert hat oder dort `dashboard_status.veraltet` auf `true` steht. Hat sich nichts geändert und ist nichts veraltet, wird nicht veröffentlicht.
1. `HusKI/dashboard.json` **direkt vorher frisch lesen** (ein anderer Agent kann inzwischen geschrieben haben) und die eigenen Änderungen darauf anwenden, nicht eine ältere Kopie zurückschreiben.
2. Prüfung nach der Liste oben.
3. **Versionsschutz – nie zurück auf eine ältere Vorlage:** Vor dem Bauen die Version der Seite prüfen, die gerade online ist (Artefakt lesen, Tag `<meta name="huski-vorlage" content="…">`), und mit der Version der Plugin-Vorlage vergleichen. Ist die Seite online **neuer** als die Plugin-Vorlage (das Plugin auf diesem Rechner ist veraltet): **nicht** die Plugin-Vorlage nehmen, sondern die Seite, die online ist, als Vorlage verwenden und dort nur den Datenblock `<script id="data">` ersetzen. Aufbau, Knöpfe und Skript der neueren Seite bleiben so erhalten. Im Bericht einen Satz ergänzen: „Hinweis: Ihr HusKI-Plugin ist veraltet (Version …), bitte unter Einstellungen → Plugins aktualisieren.“ Lässt sich die Version online nicht lesen, die Plugin-Vorlage nehmen.
   Sonst: Vorlage `templates/dashboard-vorlage.md` (HTML im Codeblock) frisch aus dem installierten Plugin lesen, nur den Datenblock ersetzen, als `HusKI/dashboard.html` speichern und **dasselbe Artefakt** aus `artefakt` (`slug`, `url`) aktualisieren. Eine neue Vorlagenversion wird dabei automatisch übernommen; fehlende Felder ergänzen wie oben beschrieben.
4. Meldet das Artefakt einen Konflikt (eine neuere Version ist schon online), nichts zusammenführen: `dashboard.json` neu lesen, neu bauen und einmal erneut veröffentlichen. Die Seite entsteht vollständig aus `dashboard.json`, deshalb ist der Neubau immer richtig.
5. **Gelungen:** `dashboard_status` auf `{"veraltet": false, "veroeffentlicht": "JJJJ-MM-TTThh:mm"}` setzen.
6. **Nicht gelungen** (Prüfung mit Fehlern, Artefakt-Werkzeug fehlt, Konflikt auch beim zweiten Versuch): nicht veröffentlichen, sondern `dashboard_status` auf `{"veraltet": true, "seit": "JJJJ-MM-TT", "grund": "<ein Satz>"}` setzen und dem Vermieter eine kurze Nachricht schicken (in geplanten Läufen als Benachrichtigung): was nicht geklappt hat und was er tun kann. Der nächste Lauf sieht die Markierung und holt das Veröffentlichen nach, auch wenn er selbst nichts geändert hat.
Kein neues Artefakt anlegen, wenn das Aktualisieren scheitert – sonst geht das Lesezeichen des Vermieters ins Leere. Fehlt `artefakt` noch (allererste Veröffentlichung), legt nur die Einrichtung oder ein Chat das Artefakt an, kein geplanter Lauf.

**Nur eine Quelle:** Das Dashboard wird immer aus `HusKI/dashboard.json` gebaut. Nie das veröffentlichte Artefakt direkt ändern: Der nächste Lauf baut es aus `dashboard.json` neu und überschreibt solche Änderungen. Arbeiten zwei Chats gleichzeitig daran, gewinnt der letzte; deshalb vor dem Schreiben `dashboard.json` frisch lesen.

## Was die Vorlage zeigt
1. **Kopf** im True-Nordic-Stil (Nordlicht-Himmel, Berge, Logo, HusKI): Begrüßung, Kurzlage, Auswahl **Alle Objekte → Objekt → Mietvertrag**, Mieteingang des Monats
2. **Monatsbilanz** (dunkles Band): was das Team diesen Monat erledigt hat und die geschätzte Zeitersparnis. Nur echte Zahlen aus `LOG.md`.
3. **So arbeitet HusKI für Sie:** animierter Fluss **Quellen** (aktiv grün / ausstehend mit roter Laterne) → **Agenten** (Funktionsname und eine Statuszeile; Rolle und Routinen erst im Aufriss) → **Ergebnisse** (Name, Anzahl). Antippen hebt Verbindungen hervor und öffnet den Aufriss
4. **Aufriss:** feine Aufschlüsselung des angetippten Elements (z. B. Belege nach Kostenart, Nebenkosten je Mieter mit Nachzahlung/Guthaben, Anlage V je Objekt, Routineaufgaben eines Agenten)
5. **Gerade passiert:** Live-Protokoll der letzten Aktionen mit Agent und Zeit
6. **Auf einen Blick:** offene Punkte, Fristen 60 Tage, Rückstand, neue Belege – gefiltert nach Auswahl
7. **Ihre Objekte** bzw. **Mietverträge** bzw. **Mietvertrag** (je nach Auswahlebene)
8. **Offene Punkte** und **Mieteingänge**

## Frag HusKI
Unten rechts sitzt der Knopf **„Frag HusKI“** mit Mikrofon. Er öffnet ein kleines Fenster mit Schnellfragen und einem Eingabefeld; ein Klick öffnet Claude mit der Frage und dem aktuellen Bezug (alle Objekte, ein Objekt oder ein Mietvertrag). Dort spricht der Vermieter per Sprachmodus weiter. (Echte Sprache direkt im Dashboard ist für den HusKI-Dienst vorgesehen.)

## Belege: Monat oder ganzes Jahr
`ergebnisse.belege.eintraege` enthält alle Belege des Wirtschaftsjahres (nicht nur den laufenden Monat). Das Dashboard zeigt standardmäßig den laufenden Monat und schaltet auf „Ganzes Jahr“ um, gruppiert nach Monaten. Die Zahl im Fluss ist die des laufenden Monats.

## Betriebskosten: laufendes Jahr statt Nullen
Im Dashboard heißt das Ergebnis immer **„Betriebskosten <Jahr>“** (wie in Mietvertrag und Gesetz), nicht „Nebenkosten“. Sieht der Mietvertrag keine Vorauszahlung vor, sondern trägt der Mieter die Kosten direkt, setze `voraus_monat` auf 0 und trage vorgestreckte Kosten als `voraus_gefordert` bzw. als Forderung im Mietkonto ein – keine Vorauszahlung erfinden.
`ergebnisse.nk` (Anzeige: „Betriebskosten <Jahr>“) hat im laufenden Jahr eine Liste `laufend` je Mieter:
`{"objekt": "...", "mieter": "...", "titel": "...", "plan_umlagefaehig": 1800, "voraus_monat": 150, "voraus_seit": "JJJJ-MM", "voraus_ist": 300, "quelle": "Wirtschaftsplan 2026 der WEG"}`
- Eigentumswohnung: `plan_umlagefaehig` aus dem Wirtschaftsplan (umlagefähige Positionen des Hausgelds, ohne Instandhaltungsrücklage und Verwaltung), anteilig für die Wohnung.
- Andere Objekte: Kosten des Vorjahres als Schätzung.
- `voraus_seit` und `voraus_ist` aus den Kontoauszügen (Nebenkostenanteil der Mietzahlungen).
Fehlen Vorauszahlungen, die laut Mietvertrag geschuldet waren, sind sie eine **Forderung an den Mieter**: als Eintrag in `forderungen` des Mietkontos (z. B. „Betriebskosten-Vorauszahlung Jan–Okt (10 × 150 €)“) und als `voraus_gefordert` beim Mieter in `nk.laufend` (mit `forderung_status`: `offen` bis die Rechnung raus ist, dann `gestellt`), damit die Prognose nicht doppelt zählt. Das Dashboard schreibt „Offene Forderung“ bzw. „In Rechnung gestellt“. Einfordern lassen sie sich, solange die Abrechnung für das Jahr noch nicht fällig ist (bis Ende der Abrechnungsfrist); danach nur noch über die Abrechnung selbst. Wurde die Vorauszahlung erst später vereinbart, gibt es für die Monate davor keine Forderung – nur das Ergebnis der Abrechnung. Fehlen Vorauszahlungen für einen Teil des Jahres, zeigt das Dashboard den fehlenden Betrag. Prüfe dann im Mietvertrag, ob die Umlage der Betriebskosten vereinbart ist, und lege einen offenen Punkt an („Nachforderung Betriebskosten Jan–Okt prüfen“). Die abgeschlossene Abrechnung des Vorjahres kommt nach `vorjahr`.

## Anlage V: Prognose im laufenden Jahr
`ergebnisse.anlagev.prognose` je Objekt:
`{"objekt": "...", "stand": "JJJJ-MM-TT", "einnahmen": [["Kaltmiete", 11760, "Kontoauszüge Jan–Dez"], …], "werbungskosten": [["Schuldzinsen Darlehen", 2140, "Zinsanteil laut Darlehenskonto"], ["AfA Gebäude (2 %)", 3180, "Kaufvertrag"], …], "ausblick": [["Nebenkosten-Nachzahlung 2026 (Prognose)", 1500, "Zufluss voraussichtlich 2027"]], "hinweise": ["…"]}`
- Zuflussprinzip: Einnahmen und Kosten zählen im Jahr der Zahlung. Offene Forderungen (z. B. Nebenkosten-Nachzahlung) gehören in `ausblick`, nicht in die Summe.
- Werbungskosten: Schuldzinsen (keine Tilgung), AfA (meist 2 % des Gebäudeanteils), Hausgeld ohne Instandhaltungsrücklage, Grundbesitzabgaben, Reparaturen, Versicherungen. Jede Zeile mit Quelle.
- Optional `grenzsteuersatz` (nur wenn der Vermieter ihn nennt) für eine grobe Euro-Schätzung der Steuerwirkung.
- Bei Vermietung an Angehörige die 66-%-Grenze der ortsüblichen Miete prüfen und als offenen Punkt anlegen, wenn unklar. Immer „Prognose, keine Steuerberatung“.

## Mein HusKI: immer dieselben Zahlen
Mit Lizenz gibt es den Kundenbereich mein.truenordic.de. **Dort darf keine Zahl stehen, die vom Dashboard abweicht.** Deshalb am Ende **jedes** Laufs – auch wenn er nichts geändert oder nicht veröffentlicht hat –, so dass Mein HusKI mindestens einmal täglich vollständig aktuell ist:
0. **Objektname überall gleich:** Bei `dashboard_veroeffentlichen`, `nebenkosten_melden` und `verwaltung_melden` als `name` immer genau den `kurzname` aus `dashboard.json` verwenden (z. B. „Lindenstraße 5“), nie eine andere Bezeichnung wie „Wohnung Aachen“ – sonst erscheint das Objekt in Mein HusKI doppelt.
1. `dashboard_veroeffentlichen` mit der reduzierten Fassung (Lage, Kennzahlen, offene Punkte, Erledigtes, Objekte; ohne Personennamen und Kontonummern). Kennzahlen und Beträge exakt wie im Dashboard.
2. `nebenkosten_melden` je Objekt mit `anlage_v`, gebaut **1:1 aus `ergebnisse.anlagev.prognose`**: jede Zeile aus `einnahmen` als `art: "einnahme"`, jede aus `werbungskosten` als `art: "werbungskosten"`, jede aus `ausblick` als `art: "info"` (nicht in der Summe). Betrag und Quelle (`hinweis`) unverändert übernehmen, nur die Formularzeile ergänzen. Mehrere Dashboard-Posten dürfen in einer Formularzeile zusammenstehen; die Summe der Zeile ist dann die Summe der Posten, die Posten stehen im Hinweis.
   - Zuordnung (Formular 2025): Miete fremd Z. 15/Kz 01, Miete an Angehörige Z. 19/Kz 03, laufende Umlagen Z. 20/Kz 04 bzw. Z. 22/Kz 05, Nachzahlungen Umlagen Z. 21/Kz 11 bzw. Z. 23/Kz 12, AfA Gebäude Z. 35/Kz 30, AfA bewegliche Güter Z. 45/Kz 60, Schuldzinsen Z. 48/Kz 33, Geldbeschaffungskosten Z. 51/Kz 34, Erhaltungsaufwand Z. 55/Kz 36, umgelegte Kosten (Grundsteuer, Hausgeld umlagefähig, Heizung, vorgestreckte Mieterkosten) Z. 75/Kz 52, nicht umgelegte Kosten (Verwaltung, Kontoführung) Z. 78/Kz 48, sonstige Z. 82/Kz 49.
3. Gegenprüfung vor dem Melden: Summe Einnahmen, Summe Werbungskosten und Überschuss/Verlust müssen auf den Cent den Werten im Dashboard entsprechen. Weicht etwas ab, erst `dashboard.json` korrigieren, dann beides melden – nie nur eine Seite.
Die übrigen Felder von `nebenkosten_melden` (Wohnfläche, Kosten, eigene Kosten, Kauf) bei jedem Aufruf vollständig mitgeben, weil der Aufruf die bisherigen Angaben ersetzt. Sie stehen dauerhaft in `HusKI/_System/mein-husKI.json` (je Objekt: `dashboard_objekt`, `wohnflaeche_m2`, `bundesland`, `jahr`, `kosten`, `eigen`, `beschlossen`, `kauf`, `anlage_v_objektzeilen`; Kosten als „Ihr Anteil“ aus dem aktuellen Wirtschaftsplan bzw. der letzten Abrechnung). Die Einrichtung legt die Datei an; fehlt sie, im Bericht sagen, welche Angaben fehlen, und nichts schätzen.

## Einheitliche Begriffe für Forderungen
Überall gleich formulieren – in Daten, Kontext-Sätzen, Entwürfen und Erklärungen:
- **offene Forderung** – der Mieter schuldet es, die Rechnung ist noch nicht raus
- **in Rechnung gestellt** – Rechnung ist verschickt, Zahlung steht aus
- **bezahlt** – Geld ist laut Kontoauszug eingegangen
Nicht verwenden: „weiterberechnen“, „noch nicht berechnet“, „als Forderung gestellt“, „Nachforderung“ für denselben Sachverhalt.

## Jede Zahl erklärt
Zu jeder errechneten Zahl gehört eine kurze, aufklappbare Erklärung „So ist gerechnet“: woher die Werte stammen (Kontoauszug, Wirtschaftsplan, Mietvertrag, Beleg) und wie gerechnet wurde. Lieber „vorläufig“ dazuschreiben als eine Scheingenauigkeit erzeugen.

## Ergebnis „Mietkonto“ (Schlüssel `monat`): kompakt statt Monatsliste
`ergebnisse.monat` heißt „Mietkonto <Jahr>“ und enthält je Objekt und Monat einen Eintrag:
`{"objekt": "...", "monat": "JJJJ-MM", "status": "belegt|erwartet", "posten": [["Miete Familie Berg", 980, "ein"], ["Hausgeld", 213, "aus"], …], "zu_klaeren": [{"titel": "…", "betrag": 412.30}]}`
Alle Beträge aus den Kontoauszügen; `erwartet`, solange Zahlungen des Monats noch fehlen. Unklare Posten nicht in `posten`, sondern in `zu_klaeren`. Kosten, die der Vermieter vorgestreckt hat und die laut Mietvertrag der Mieter trägt (z. B. Strom/Gas, weil der Versorger noch auf ihn lief), stehen als Ausgabe in `posten` **und** zusätzlich in `forderungen`: `[{"titel": "…", "betrag": 412.30, "mieter": "…", "status": "offen|gestellt|bezahlt"}]`. Dazu einen offenen Punkt und einen Entwurf der Rechnung an den Mieter anlegen. Steuerlich: Ausgabe im Jahr der Zahlung, die Erstattung ist Einnahme im Jahr des Zahlungseingangs (Anlage V `ausblick`, solange offen). Das Dashboard zeigt daraus drei Kacheln (Einnahmen, Ausgaben, Überschuss), die Posten „Zu klären“, ein Balkendiagramm über zwölf Monate und erst nach Antippen eines Monats dessen Posten – keine lange Monatsliste mehr.

## Instandhaltung: jeder Vorgang mit Kontext und Zahlungsstand
Jeder Eintrag in `ergebnisse.instand` bekommt `kontext`: ein bis zwei Sätze, worum es geht und warum – verständlich ohne Vorwissen (z. B. „Die WEG will das Haus von Gas auf Fernwärme umstellen. Dafür holen Sie und die Verwaltung Angebote ein; beschlossen wird in der Eigentümerversammlung.“). Bei erledigten Arbeiten zusätzlich `zahlung`: „bezahlt · 18. Nov.“ (aus dem Kontoauszug) oder „offen“, solange die Rechnung nicht bezahlt ist.

## Korrespondenz: nur Offenes, mit Kontext und Inhalt der Antwort
`ergebnisse.entwuerfe` heißt im Dashboard „Korrespondenz“ und zeigt nur, was noch offen ist (Entwurf zur Freigabe, nicht zugestellt, versendet ohne Antwort). Beantwortetes rutscht zugeklappt unter „Erledigt“.
- `kontext`: **ein Satz in Klartext**, worum es geht und was als Nächstes passiert – verständlich ohne Vorwissen. Bei Unzustellbarkeit den Grund erklären (z. B. „Adresse leitet an eine andere Firma weiter, deren Server hat abgelehnt – anrufen und richtige Adresse erfragen“), keine Kürzel, keine Firmennamen ohne Erklärung.
- `antwort`: **was in der Antwort steht**, nicht nur dass eine kam – z. B. „Keldenich: Besichtigung am 20.01. bestätigt“ oder „Dormanns: Absage, keine Kapazität“.
- `offen: true` nur, wenn trotz Antwort noch etwas zu tun ist (dann bleibt der Eintrag oben).

## Entwürfe: Status ehrlich und mit Kontext
Jeder Eintrag in `ergebnisse.entwuerfe` hat einen `status`:
- „Entwurf“ – wartet auf die Freigabe des Vermieters (gelb)
- „von Ihnen versendet“ – neutral; dazu `antwort`: z. B. „Antwort erhalten · 13. Dez.“ oder „bestätigt“ (grün). Fehlt `antwort`, zeigt das Dashboard automatisch „noch keine Antwort · seit X T.“, ab sieben Tagen gelb. Bei Mails ohne erwartete Antwort `antwort_erwartet: false` setzen.
- „nicht zugestellt“ – wenn eine Mail zurückkommt (Unzustellbar-Meldung, falsche Adresse). Immer gelb, nie grün; dazu `hinweis` mit dem Grund und dem nächsten Schritt (z. B. „Adresse unbekannt – bitte richtige Mailadresse prüfen“) und einen offenen Punkt anlegen.
Den Antwortstatus prüft der Postbote bei jedem Lauf im Posteingang nach.

## Mietkonto: kumuliert im laufenden Wirtschaftsjahr
Die Hauptzahl im Dashboard ist das kumulierte Mietkonto des laufenden Wirtschaftsjahres (bei Vermietung = Kalenderjahr), nicht der Monat. Je Eintrag in `zahlungen.je_mieter` zusätzlich pflegen:
- `jahr_soll`, `jahr_ist` – Soll- und Ist-Miete seit 1. Januar (aus Mietvertrag und Kontoauszügen)
- `letzte_zahlung` – `{"datum": "JJJJ-MM-TT", "betrag": 980, "fuer": "JJJJ-MM"}`; `fuer` ist der Monat, für den die Zahlung gilt. Datum und Betrag immer aus den Kontoauszügen bzw. Umsätzen ablesen (Buchungstag, Verwendungszweck), nicht schätzen
und auf Ebene `zahlungen`: `kumuliert_seit` (z. B. `2026-01-01`). `soll`, `ist` und `status` beziehen sich weiter auf den aktuellen Monat und erscheinen nur noch als Nebeninfo. Rückstände immer aus dem kumulierten Saldo ableiten, nicht aus dem laufenden Monat.

## Ein Vorgang, ein Punkt (ab 0.9.52)
Jeder Vorgang steht in der Liste der offenen Punkte genau einmal. Vor dem Anlegen eines Punktes alle Aufgaben, Fristen und WEG-Beschlüsse nach Kennung, Firma, Person und Thema durchsuchen; gibt es den Vorgang, den bestehenden Punkt ändern. Termine (`fristen` mit `art: "termin"`) und Fristen tragen dieselbe `vorgang`-Kennung wie der zugehörige Punkt. Die Prüfung meldet als **Fehler**: zwei offene Punkte mit derselben Kennung und derselben Zuständigkeit, und `stand`, `faellig` oder `datum` mit Uhrzeit (das Dashboard zeigt sonst „in NaN Tagen“). Als **Hinweis** meldet sie ähnliche Titel und neue Punkte, die einem schon erledigten ähneln (ab 0.9.53; dann zuerst in der Ablage nachsehen, ob es das schon gibt); jeden Hinweis vor dem Veröffentlichen prüfen.

## Offene Punkte: immer erklärt, immer abhakbar
Jede Aufgabe, Frist und jeder WEG-Beschluss im Dashboard braucht neben Titel und Datum diese Felder – sonst ist der Punkt für den Vermieter wertlos:
- `id` – stabil und eindeutig (z. B. `a-therme-2027`), damit „Erledigt“ den richtigen Punkt trifft
- `beschreibung` – worum es geht, zwei bis drei Sätze in Klartext
- `warum` – Folge, wenn nichts passiert (Frist, Geld, Rechtsfolge)
- `quelle` – `{"art": "Rechnung|Mail|Protokoll|Mietvertrag|Bescheid|…", "titel": "…", "datum": "JJJJ-MM-TT"}`, ohne Personen- oder Kontonummern
- `naechster_schritt` – konkret, z. B. „Entwurf an die Verwaltung liegt bereit“
Fehlt dir eine Angabe, formuliere sie aus Beleg, Mail oder Vertrag; erfinde nichts – schreibe dann ehrlich „Noch offen: …“.

Das Dashboard zeigt unter „Dringend“ nur die fünf nächsten Punkte als kurze Checkliste, streng nach Fälligkeit sortiert (Überfälliges steht damit oben; „dringend“ ändert die Reihenfolge nicht, nur die Farbe; ab Vorlage 0.9.46); der Rest steht hinter „Alle offenen Punkte anzeigen“ – das öffnet eine eigene Ansicht über die volle Breite mit „Zurück zur Übersicht“. Ein Kreis davor hakt ab, ein Klick auf den Titel klappt die Erklärung direkt in der Liste auf, mit den Knöpfen **Erledigt**, **Später** und **Mit HusKI besprechen**. Titel darum kurz halten (max. ca. 60 Zeichen), Details gehören in `beschreibung`. Sie öffnen Claude mit einem vorformulierten Satz („HusKI: Offener Punkt erledigt – „…“ (Objekt) …“). Kommt so ein Satz:
1. Den Punkt in den Daten finden (Titel und Objekt), bei Unklarheit kurz nachfragen.
2. `status` auf `erledigt` setzen, `erledigt_am` eintragen, LOG-Eintrag schreiben. Fragen, ob es einen Beleg dazu gibt, wenn das naheliegt (z. B. Rechnung des Handwerkers).
3. Bei „Später“: nach dem neuen Datum fragen und `faellig` ändern.
4. Das Dashboard neu veröffentlichen (gleiches Artefakt).

## Knöpfe bleiben auf der Seite (ab Vorlage 0.9.45)
„✓ Erledigt“, der Kreis zum Abhaken, „Später“ (mit Datumsfeld) und das Feedback-Formular öffnen **keinen** neuen Claude-Tab mehr. Die Seite zeigt die Änderung sofort und speichert sie in der Datenbank des Artefakts (Sammlung `aenderungen`, Felder `art`, `key`, `titel`, `objekt`, `neu`, `antworten`, `zeit`, `status: "neu"`). Der nächste Lauf eines Helfers übernimmt sie nach `templates/agenten/_gemeinsam.md` Abschnitt 5, Schritt 0, in die Ablage, ins Logbuch und in `dashboard.json`. Arbeitest du im Chat am Dashboard, übernimm offene Einträge genauso, bevor du veröffentlichst. Bis zur Übernahme liest die Seite die offenen Einträge (`status: "neu"`) selbst aus der Datenbank und zeigt die Punkte weiter als erledigt bzw. verschoben, auch nach einer neuen Veröffentlichung (ab Vorlage 0.9.47). Kann die Seite nicht speichern (kein Datenbankzugriff), fällt sie auf den alten Weg zurück und öffnet den Chat mit dem vorformulierten Satz.

**„Mit HusKI besprechen“** öffnet den Claude-Chat des Objekts, wenn in `objekte[]` das Feld `claude_chat` (Link `https://claude.ai/chat/…` oder `https://claude.ai/project/…`) steht, und legt die Frage zum Punkt in die Zwischenablage (Hinweis „Frage kopiert. Im Chat mit ⌘V einfügen und senden.“). Fehlt das Feld, öffnet der Knopf wie bisher einen neuen Chat mit der Frage. Den Link fragt die Einrichtung je Objekt ab („Haben Sie einen Chat oder ein Projekt in Claude für dieses Objekt?“).

## Testphase: Feedback-Aufgabe
Solange HusKI in der Testphase ist, gehört `"testphase": {"feedback_faellig": "<Einrichtungsdatum + 14 Tage>", "erledigt": false}` in die `dashboard.json` (oberste Ebene). Das Dashboard zeigt dann unter „Bei Ihnen“ den Punkt „Feedback an True Nordic geben“ (antippen öffnet das Formular auf der Seite; „Lieber per Sprache im Chat“ startet `/feedback`) und bei „Frag HusKI“ die Schnellfrage „Feedback zu HusKI geben“. Nach einem Feedback nach Skill `huski-feedback` setze `erledigt` auf `true` und veröffentliche das Dashboard neu.

## Lesezeichen
Beim ersten Anzeigen empfehlen: „Legen Sie sich das Dashboard als Lesezeichen an, dann sind Sie mit einem Klick da.“ Am Computer ⌘D (Mac) bzw. Strg+D (Windows) auf der geöffneten Seite, auf dem Handy im Browser „Teilen → Zum Home-Bildschirm“. Der Link bleibt dauerhaft gleich.

## Wortwahl
HusKI versendet nichts selbst. Statt „versendet“ immer „von Ihnen versendet“ bzw. „Entwurf freigegeben“.

## Gestaltung
Corporate Design von True Nordic (wie truenordic.de): Schrift Schibsted Grotesk, Tinte `#0C1029`, Nordlicht-Mint `#04D9A6` / `#00876A`, Linien `#E2E7ED`, Flächen `#EEF4F7`, Himmelsverlauf mit Mint, Violett und Blau. Nicht abändern; Änderungen am Design nur im Plugin-Repository.

Grundsatz: nordisch ehrlich. Nur zeigen, was wirklich passiert ist; keine erfundenen Aktivitäten, keine Agenten ohne echte Aufgabe.


## Auf einen Blick (ab 0.8.0)
- Nur zwei Kacheln: **Offene Punkte** (öffnet die Gesamtliste) und **Offene Forderungen** (Summe aller nicht bezahlten `forderungen` im Mietkonto; darunter „Mieten: alle eingegangen“ oder der Mietrückstand im Jahr; Klick springt zum Forderungskasten im Mietkonto).
- Darunter die Liste **Anstehende Termine**: die nächsten sechs Einträge aus `fristen` ab heute, mit Datum, „Termin“ oder „Frist“ und aufklappbaren Details (beschreibung, naechster_schritt, quelle). Echte Termine (Besichtigung, Versammlung, Wartung, Ablesung) mit `"art": "termin"` kennzeichnen.
- Der Testphasen-Punkt „Feedback an True Nordic geben“ hat Details und einen Knopf „Feedback starten“.

## Agenten direkt starten (ab Vorlage 0.9.23)
- Jeder Agent in `agenten[]` trägt `trigger_id` (Kennung seiner geplanten Aufgabe, `trig_…`), oben steht `gesamtlauf_trigger` (geplante Aufgabe „HusKI Gesamtlauf – <Objekt>“ ohne Zeitplan, nur auf Knopfdruck, Ablauf wie Befehl `/jetzt`).
- Damit die Knöpfe „Alles jetzt erledigen“ und „Jetzt starten“ die Aufgaben direkt starten, braucht das Dashboard-Artefakt die Fähigkeit `mcp` mit dem Konnektor „Claude Code Remote“ und dem Werkzeug `fire_trigger`. Gesamterklärung beim Artefakt: `{"sample":{}, "mcp":{"servers":[{"server":"Claude Code Remote","tools":["fire_trigger"]}]}}` (erst erklären, dann veröffentlichen). Beim ersten Klick fragt Claude den Vermieter einmal um Erlaubnis.
- Fehlen Kennung oder Fähigkeit, öffnen die Knöpfe wie bisher Claude mit dem fertigen Befehl.


## Live-Status (ab Vorlage 0.9.24)
Das Dashboard fragt alle 15 Sekunden mit `list_triggers` ab, welche geplanten Aufgaben gerade laufen: Die Lampe des Agenten blinkt gelb, rot bei Fehler, der Knopf zeigt „Läuft …“. Den Schritt im Gesamtlauf liest es aus der Sammlung `laeufe` der Artefakt-Datenbank (siehe `/jetzt`). Dafür muss das Artefakt erklären: `{"sample":{}, "db":{}, "mcp":{"servers":[{"server":"Claude Code Remote","tools":["fire_trigger","list_triggers"]}]}}`. Fehlt eine Fähigkeit, zeigt die Seite einfach keinen Live-Status.

## Handy-Ansicht und Anrede (ab Vorlage 0.9.32)
- Unter etwa 700 px Breite zeigt die Vorlage statt des Flussdiagramms „Ihr Team“: eine Gesamtzeile („7 von 8 Helfern ok“, darunter welcher Agent einen Hinweis hat), aufklappbar zu einer Zeile je Agent mit Ampelpunkt (gelb, wenn die Quelle, die dieser Agent holt, als `veraltet` markiert ist, oder wenn der Agent `warnung: true` trägt), die Quellen in einer Zeile, den Knopf „Alles jetzt erledigen“ und darunter die Ergebnisse als Liste. Am Computer bleibt das Flussdiagramm.
- `letzter_lauf` immer als `JJJJ-MM-TTThh:mm` (oder `JJJJ-MM-TT`) pflegen; die Vorlage macht daraus „heute 11:03“, „gestern 15:10“ oder „17.12.“.
- `anrede`: `"Sie"` (Standard) oder `"du"`. Die Vorlage passt ihre eigenen Texte an; Texte in `dashboard.json` (Ergebnisse, Protokoll, Status wie „von Ihnen versendet“) in derselben Anrede schreiben.
- „Gerade passiert“ fasst Läufe ohne Neues zu einer Zeile zusammen. Protokolltexte des Gesamtlaufs beginnen mit „Gesamtlauf“.
- Die Statusleiste eines Laufs steht oben, verschwindet 90 Sekunden nach „fertig“ und lässt sich antippen und schließen.
- **Offene Forderungen nach Rechnung (ab 0.9.33):** Das Mietkonto gruppiert `forderungen` nach Kennung `vorgang` – eine Zeile je Rechnung mit Nummer, Inhalt, Versanddatum, Fälligkeit, Status und Summe (auf den Cent), Positionen aufklappbar; Forderungen ohne Kennung als „Ohne Rechnung“. Kopfdaten stehen in `ergebnisse.monat.rechnungen[]`: `{"vorgang","objekt","mieter","inhalt","versendet":"JJJJ-MM-TT","faellig":"JJJJ-MM-TT","quelle"}`. Fällig in 7 Tagen: gelb, überfällig: rot. Betriebskosten und Ausblick der Anlage V verweisen auf die Rechnung („Zum Mietkonto ›“).
- **Seitenaufbau ab 0.9.34 (Computer und Handy):** Kopf (mit offenen Forderungen und Fälligkeit) → Monatsbilanz „<Monat> · für Sie erledigt“ → „Bei Ihnen zu tun“ → Mietkonto mit Forderungen nach Rechnung → Termine → „Ihr Team“ (Statuszeile, Quellen, „Alles jetzt erledigen“; Flussdiagramm am Computer aufklappbar) → Ergebnisse als Liste mit Details darunter → Objekte → Verlauf (drei Einträge, Rest eingeklappt). „Auf einen Blick“ entfällt. Mindestschrift 14 px, Gelb #8a5a10, Grün #006b54, Ampelpunkte mit Zeichen, Tippflächen 44 px, Telefonnummern als Anruf-Link. Systembegriffe werden beim Anzeigen in Klartext übersetzt (Eingangsordner, Komplettlauf, Tagesordnungspunkt); trotzdem in den Daten möglichst Klartext schreiben.
- **Feinschliff 0.9.34:** Seite (Kopf und Inhalt) einheitlich 1.100 px breit. Kopf nur mit Logo, Stand, Begrüßung, Objektauswahl und Lagezeile: „Mieten ausgeglichen“ bzw. „… Miete offen“, darunter die Summe in Rechnung gestellt und klein und farbig „davon … fällig bis …“ (früheste Fälligkeit aus `ergebnisse.monat.rechnungen`; „überfällig seit“, wenn verstrichen). Am Computer: „Ihr Team“ mit Statuszeile und Knopf, darunter das Flussdiagramm eingeklappt („So arbeitet HusKI – Ablauf anzeigen“), ohne Agentenliste; auf dem Handy Liste, Diagramm eingeklappt. Im Mietkonto-Detail klappen die Forderungen nach Rechnung an Ort und Stelle auf. Monatsbilanz auf dem Handy oben und links ausgerichtet, kurze Beschriftungen.
- **Aufbau ab 0.9.35:** Computer: Kopf mit Nordlicht (einziges auffälliges Element), darunter eine Zeile mit Monatsbilanz als Satz und Team-Status mit „Alles jetzt erledigen“, dann **ein** weißes Blatt mit „Bei Ihnen zu tun“ (bis zu acht Punkte) links und Ergebnisse plus Termine rechts, Verlauf eingeklappt unten auf dem Blatt. Keine Verläufe, keine Schatten, keine Großbuchstaben-Etiketten; Text schwarz oder grau, Farbe nur für überfällig (rot) und fällig in 14 Tagen (braun). Handy: eine Spalte wie bisher. **Details öffnen als eigene Ansicht** mit „‹ Übersicht“ und einer Leiste aller Ergebnisse plus „Team“ (Flussdiagramm und alle Agenten); Zurück landet an derselben Stelle, die Browser-Zurück-Taste funktioniert. Ein Klick auf die Lagezeile im Kopf öffnet das Mietkonto.
- **Flussdiagramm ab 0.9.35 (Team-Ansicht):** drei Listen mit feinen Trennlinien (Quellen, Agenten in einer Spalte, Ergebnisse), Quellen und Ergebnisse senkrecht mittig. In Ruhe nur blasse Linien; Antippen oder Mauszeiger hebt die Wege eines Elements hervor. Zeichen nur bei Hinweisen, keine Häkchen. Agenten mit Name, Uhrzeit und Ergebnis (bis drei Zeilen). Computer-Symbol nur, wenn es Agenten unterscheidet, sonst ein Satz darunter.
- **Belege ab 0.9.35:** immer das ganze Jahr. Balken je Kostenart (umlagefähig dunkelgrün, vorgestreckt und vom Mieter erstattet hellgrün, selbst getragen grau), Klick filtert die Liste. Kennzahlen: Belege, Summe, umlagefähig (über die Betriebskostenabrechnung), vorgestreckt (per eigener Rechnung an den Mieter, nur wenn vorhanden). Liste nach Monaten aufklappbar (aktueller Monat offen) mit Anzahl, Mieter-Anteil und Summe; Belege darunter mit Datum, Text, Kostenart klein und Betrag. Ist nur ein Teil eines Belegs umlagefähig (z. B. Hausgeld laut Wirtschaftsplan), trägt der Eintrag `umlagefaehig` (Betrag in Euro) und `umlage_quelle`. Vom Vermieter vorgestreckte und an den Mieter weiterberechnete Kosten bekommen die Kostenart „Vorgestreckte Mieterkosten“ und die `vorgang`-Kennung der Rechnung, nie „zu klären“, sobald die Rechnung gestellt ist.
- **Objekt- und Jahresauswahl in den Detailansichten (ab 0.9.35):** Der Kopf jeder Detailansicht zeigt die Objektauswahl. Gibt es in `dashboard.json` ein `archiv` mit mindestens einem abgeschlossenen Jahr (`archiv.<JJJJ>.ergebnisse`, `abgeschlossen`, `bilanz`), erscheint zusätzlich die Jahresauswahl; ein Archivjahr wird mit Hinweis „Abgeschlossenes Jahr …“ angezeigt. Die Übersicht zeigt immer das laufende Jahr. Beim Jahreswechsel kopiert der erste Lauf im neuen Jahr `ergebnisse` ins Archiv, bevor er etwas für das neue Jahr einträgt (siehe Agenten-Anweisungen, `_gemeinsam.md` 2a). Archivjahre nie überschreiben, nur ergänzen.
- **Mietkonto ab 0.9.35:** Kennzahlen, dann „Offene Forderungen“ als schlichte Tabelle nach Rechnung (ohne Rahmen), dann „Einnahmen und Ausgaben je Monat“ als Balkendiagramm, darunter die Posten des gewählten Monats oder mit „Ganzes Jahr ansehen“ alle Posten des Jahres kumuliert (gleichnamige Posten zusammengefasst, mit Anzahl der Buchungen). Posten deshalb je Monat gleich benennen, z. B. „Miete Familie Berg“, ohne Monatsnamen.
- **Reihenfolge und Namen ab 0.9.35:** Ergebnisse überall (Übersicht, Detail-Leiste, Flussdiagramm) nach Wichtigkeit: Einnahmen & Ausgaben (Schlüssel `monat`, früher „Mietkonto“), Korrespondenz, Instandhaltung, Betriebskosten, Belege, Anlage V, zuletzt Team. Die Aufstellung offener Forderungen nach Rechnung steht nur unter Einnahmen & Ausgaben; Betriebskosten und Anlage V verweisen per Link dorthin. Ausgabe-Posten eines Monats, zu denen ein Beleg mit gleichem Betrag im selben Monat existiert, sind mit „Beleg ›“ verlinkt.
- **Helfer (ab 0.9.38, vorher „KI-Agenten“):** Die Team-Ansicht heißt „Ihre Helfer“. Im ganzen Dashboard steht „Helfer“, nie „Agenten“ (Markenregel). Im Flussdiagramm sind in Ruhe nur die Wege mit Hinweis kräftig (gelb: Quelle mit Hinweis → Agent mit Hinweis → seine Ergebnisse), alle anderen Linien nur angedeutet; Antippen oder Zeigen hebt die Wege eines Elements grün hervor.


## Bank-Freigabe im Gesamtlauf (ab 0.9.36)
Wartet der Gesamtlauf auf die Bank (`laeufe/<Startzeit>.zustand` = „wartet“), zeigt die Statusleiste oben den Knopf **„Ich habe in der App freigegeben“**. Der Klick schreibt `freigabe_bestaetigt: true` (und `freigabe_zeit`) in dasselbe Dokument; erst danach schließt der Lauf die Bank-Anmeldung genau einmal ab. Die Sitzung bleibt danach bis zu 10 Stunden aktiv, weitere Läufe des Tages brauchen keine neue Freigabe. Nach dem Druck auf „Alles jetzt erledigen“ blendet die Leiste ältere Läufe aus und zeigt „HusKI startet …“, bis der neue Lauf seinen Status schreibt.


## Klick-Zeichen und Zahlenformat (ab 0.9.36)
- **▾** hinter dem Titel: die Zeile klappt an Ort und Stelle auf (aufgeklappt **▴**). **›**: die Zeile führt in eine andere Ansicht. Ohne Zeichen: nicht klickbar. Gilt in allen Ansichten, am Computer und auf dem Handy; neue aufklappbare Elemente bekommen `<i class="car"></i>` im Titel.
- Derselbe Betrag steht überall gleich (z. B. Forderungen auf den Cent, Ergebnis Anlage V auf den Cent). Summen auf volle Euro. Negative Beträge mit echtem Minus „−“.
- Gelb nur für offen, in Rechnung gestellt oder Warnung; Grün nur für erledigt/eingegangen; Statuszeilen ohne Befund grau.

- Schriftgrößen nur aus der Reihe 12 (Diagrammbeschriftung) · 13 (Zusatzinfo) · 14 (Tabellen, Nebentext) · 15 (Listenzeilen) · 16 (Lagesatz) · 18 fett (Abschnittsüberschriften) · 24 (Kennzahlen) · 32/26 (Titel); keine halben Größen. Karten: Radius 20, feine Linie, kein Schatten.
- Eine Fluchtlinie: Am Computer beginnen alle Inhalte (Kopf, Zeilen außerhalb der Karten, Zurück-Link, Tabs, Fußzeile, Karteninhalte) 32 px innerhalb der Kartenkante; auf dem Handy Karteninhalt und Kopf 20 px.


## Live-Status bei der Bank (ab 0.9.42)
Läuft die Bank über HusKI Kontoblick, setzt der Gesamtlauf beim Bank-Schritt **nicht** „wartet“ (meist ist keine TAN nötig). Nur wenn Kontoblick eine TAN verlangt, schreibt er `zustand: "wartet"` mit `tan_seite: true`; das Dashboard zeigt dann „TAN erforderlich – bitte auf der Seite in Ihrem Browser eingeben“ ohne Knopf. Der Knopf „Ich habe in der App freigegeben“ erscheint nur noch beim alten Weg ohne Kontoblick.
