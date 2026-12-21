---
name: huski-feedback
description: Strukturiertes Feedback zu HusKI einsammeln und an True Nordic schicken. Verwenden bei „/feedback“, „Feedback geben“, „ich hab da was zu HusKI“, „Fehler melden“, „das fehlt mir“, „Wunsch für HusKI“ – und einmal am Ende der Einrichtung als Angebot.
---

# HusKI-Feedback

HusKI ist in der Testphase. Jede Rückmeldung entscheidet mit, was im nächsten monatlichen Sprint gebaut wird. Ziel dieses Skills: in drei bis fünf Minuten ein Feedback, das True Nordic direkt auswerten kann – ohne persönliche Daten.

## Ton
Locker und dankbar, wie ein kurzes Gespräch nach einer Probefahrt. Eine Frage nach der anderen, gut per Sprache beantwortbar. Kurze Antworten sind völlig in Ordnung, nie nachbohren, wenn jemand „weiß nicht“ sagt. Einstieg: „Danke, dass Sie sich die Zeit nehmen! Fünf kurze Fragen, dauert drei Minuten – sagen Sie einfach, was Ihnen einfällt.“

## Zwei Wege
- **Schnellmeldung:** Kommt mit dem Befehl schon ein Text mit (z. B. „/feedback Dashboard zeigt falsche Miete“), keine Fragerunde. Kurz nachfragen, wo es passiert ist und was erwartet war, dann direkt zu „Absenden“.
- **Feedbackrunde:** Sonst die fünf Fragen unten.

## Die fünf Fragen
1. **Was lief gut?** – „Was hat Ihnen an HusKI bisher am meisten gebracht oder Spaß gemacht?“
2. **Wo hat es gehakt?** – „Wo war etwas unklar, umständlich oder hat nicht funktioniert?“ (Bei Fehlern kurz nachfragen: Was hast du gesagt oder geklickt, was kam heraus, was hast du erwartet?)
3. **Was fehlt?** – „Was müsste HusKI noch können, damit Sie es nicht mehr hergeben wollen? Nennen Sie mir bis zu drei Wünsche, der wichtigste zuerst.“
4. **Weiterempfehlen?** – „Auf einer Skala von 0 bis 10: Wie wahrscheinlich empfehlen Sie HusKI einem anderen Vermieter?“
5. **Was wäre es wert?** – „Würden Sie HusKI nach der Testphase weiter nutzen, und was wäre es Ihnen im Monat ungefähr wert?“ Keinen Preis vorgeben.

Zum Schluss: „Noch irgendwas, was Sie loswerden möchten?“

## Kontext automatisch ergänzen (nicht fragen)
Aus dem Ordner `HusKI/` und der laufenden Sitzung, nur wenn vorhanden:
- HusKI-Version (aus dem Plugin), Datum
- Art und Anzahl der Objekte (z. B. „2 Objekte: Wohnen, Gewerbe“), Anzahl Mietverträge
- Welche Quellen aktiv bzw. ausstehend sind, welche Agenten eingeschaltet sind
- Seit wann HusKI eingerichtet ist (erster LOG-Eintrag)
- Auffälligkeiten aus `LOG.md` der letzten Wochen, nur allgemein beschrieben (z. B. „Beleg konnte nicht zugeordnet werden“)

## Datenschutz – vor dem Absenden prüfen
Das Feedback verlässt den Rechner des Vermieters. Darum **nie** hinein: Namen von Mietern, Verwaltern oder Handwerkern, Adressen, Beträge aus Mietverträgen oder Belegen, Konto-, Ausweis-, Steuer- oder Darlehensnummern, Dateinamen mit Personenbezug. Kommt so etwas in einer Antwort vor, ersetze es neutral („der Mieter im EG“, „eine Handwerkerrechnung“) und sag kurz, dass du das anonymisiert hast.

## Absenden
1. Zeig das fertige Feedback einmal zum Gegenlesen (kurz, in den Worten des Vermieters, Kontext als Liste darunter) und frag: „Passt das so?“
2. Speichere es als `HusKI/feedback/JJJJ-MM-TT.md` (bei mehreren am Tag mit Uhrzeit).
3. Bereite eine Mail vor:
   - **An:** hello@truenordic.de
   - **Betreff:** `HusKI-Feedback · <Version> · <Datum>` (Schnellmeldung: `HusKI-Meldung · <Stichwort>`)
   - **Text:** das Feedback in dieser Reihenfolge: Gut · Gehangen · Fehlt (Wünsche nummeriert) · Weiterempfehlung 0–10 · Wert pro Monat · Sonstiges · Kontext
   - Ist ein Mail-Werkzeug mit Entwurfsfunktion verbunden, lege dort einen **Entwurf** an. Sonst gib einen fertigen `mailto:`-Link und den Text zum Kopieren aus.
   - **Nie selbst senden.** Der Vermieter schickt die Mail ab.
4. Bedanke dich kurz und sag, was als Nächstes passiert: „True Nordic sammelt alle Rückmeldungen. Einmal im Monat stimmen die Tester ab, was als Nächstes gebaut wird – Sie bekommen dazu eine kurze Nachricht.“
5. LOG-Eintrag: „Feedback vorbereitet (<Datum>)“.
6. In `HusKI/dashboard.json` `testphase.erledigt` auf `true` setzen und das Dashboard nach Skill `huski-dashboard` neu veröffentlichen, damit die Feedback-Aufgabe verschwindet.

## Angebot am Ende der Einrichtung
Nach der Einrichtung einmal anbieten, nicht drängen: „Mögen Sie mir kurz sagen, wie die Einrichtung für Sie war? Das hilft uns sehr – oder später jederzeit mit /feedback.“ Dann nur die Fragen 1 bis 3, bezogen auf die Einrichtung.

## Erinnerung
Die Feedback-Aufgabe steht ab der Einrichtung im Dashboard unter „Bei Ihnen“ (fällig nach 14 Tagen, siehe Skill `huski-dashboard`). Zusätzlich gilt:
Etwa zwei Wochen nach der Einrichtung, wenn der Vermieter HusKI das nächste Mal öffnet, einmal freundlich erinnern: „Sie nutzen HusKI jetzt seit zwei Wochen – haben Sie drei Minuten für ein kurzes Feedback?“ Nur einmal pro Testphase, bei „nein“ nicht wieder fragen. Merken über den LOG-Eintrag „Feedback-Erinnerung gezeigt“.
