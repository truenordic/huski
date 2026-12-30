#!/usr/bin/env python3
"""HusKI-Dashboard prüfen, bevor es veröffentlicht wird.

Ein Vorgang (z. B. eine Rechnung an einen Mieter) steht oft an mehreren
Stellen im Dashboard: offener Punkt, Korrespondenz, Forderung im Mietkonto,
Ausblick in der Anlage V. Dieses Skript sucht alle Stellen je Vorgang und
meldet Widersprüche.

Aufruf:
    python3 dashboard_check.py HusKI/dashboard.json
    python3 dashboard_check.py HusKI/dashboard.html      (liest den Datenblock)
    python3 dashboard_check.py HusKI/dashboard.json --liste   (zeigt alle Stellen je Vorgang)
    python3 dashboard_check.py HusKI/dashboard.json --html HusKI/dashboard.html
        (prüft zusätzlich, ob das Skript der fertigen Seite fehlerfrei startet; braucht Node.js)

Ergebnis: Exit-Code 0 = in Ordnung, 1 = Fehler gefunden (nicht veröffentlichen),
2 = Datei nicht lesbar. Nur Python-Standardbibliothek.
"""
import json
import re
import sys

# Rechnungs- oder Vorgangsnummern wie GB23-2026-01, L5-2026-3, RE-2026-0042
NR = re.compile(r"\b[A-ZÄÖÜ]{1,6}\d{0,4}-\d{4}-\d{1,4}\b")
EUR = re.compile(r"(\d{1,3}(?:\.\d{3})+(?:,\d{1,2})?|\d+(?:,\d{1,2})?)\s*€")


def lade(pfad):
    with open(pfad, encoding="utf-8") as f:
        s = f.read()
    if pfad.lower().endswith((".html", ".htm")):
        m = re.search(r'<script id="data" type="application/json">(.*?)</script>', s, re.S)
        if not m:
            raise ValueError("kein Datenblock <script id=\"data\"> gefunden")
        s = m.group(1)
    return json.loads(s)


def kennungen(v):
    if not v:
        return []
    return [v] if isinstance(v, str) else [x for x in v if isinstance(x, str)]


def euro(text):
    werte = []
    for t in EUR.findall(text or ""):
        try:
            werte.append(float(t.replace(".", "").replace(",", ".")))
        except ValueError:
            pass
    return werte


def de(x):
    return f"{x:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".") + " €"


def stellen(D):
    """Alle Einträge, die einen Vorgang tragen können, mit lesbarer Stelle."""
    out = []

    def add(wo, titel, text, vorgang, phase=None, betrag=None, erledigt=None, summe=None):
        out.append(dict(wo=wo, titel=titel or "", text=text or "", vorgang=kennungen(vorgang),
                        phase=phase, betrag=betrag, erledigt=erledigt, summe=summe))

    for o in D.get("objekte", []):
        on = o.get("kurzname", o.get("id", ""))
        for a in o.get("aufgaben", []):
            add(f"Offene Punkte ({on})", a.get("titel"), a.get("titel"), a.get("vorgang"),
                betrag=a.get("betrag"), erledigt=a.get("status") == "erledigt")
        for f in o.get("fristen", []):
            add(f"Fristen ({on})", f.get("titel"), f.get("titel"), f.get("vorgang"))
        for b in (o.get("weg") or {}).get("beschluesse", []):
            add(f"WEG-Beschlüsse ({on})", b.get("titel"), b.get("titel"), b.get("vorgang"),
                erledigt=b.get("status") == "erledigt")

    E = D.get("ergebnisse", {})
    for e in (E.get("entwuerfe") or {}).get("eintraege", []):
        st = (e.get("status") or "").lower()
        ph = "bezahlt" if "bezahlt" in st else "versendet" if re.search(r"versendet|verschickt|gesendet", st) \
            else "nicht versendet" if "entwurf" in st else None
        add("Korrespondenz", e.get("titel"), e.get("titel"), e.get("vorgang"), phase=ph, betrag=e.get("betrag"))
    for e in (E.get("belege") or {}).get("eintraege", []):
        add("Belege", e.get("titel"), e.get("titel"), e.get("vorgang"))
    for e in (E.get("instand") or {}).get("eintraege", []):
        add("Instandhaltung", e.get("titel"), e.get("titel"), e.get("vorgang"))
    FS = {"offen": "nicht versendet", "gestellt": "versendet", "bezahlt": "bezahlt"}
    for m in (E.get("monat") or {}).get("eintraege", []):
        for f in m.get("forderungen", []) or []:
            add(f"Mietkonto, Forderung {m.get('monat', '')}", f.get("titel"), f.get("titel"), f.get("vorgang"),
                phase=FS.get(f.get("status")), summe=f.get("betrag"))
        for z in m.get("zu_klaeren", []) or []:
            add(f"Mietkonto, zu klären {m.get('monat', '')}", z.get("titel"), z.get("titel"), z.get("vorgang"))
    for n in (E.get("nk") or {}).get("laufend", []) or []:
        add("Betriebskosten", n.get("titel"), n.get("titel"), n.get("vorgang"),
            phase=FS.get(n.get("forderung_status")))
    for p in (E.get("anlagev") or {}).get("prognose", []) or []:
        for a in p.get("ausblick", []) or []:
            if isinstance(a, dict):
                t, b, q, v = a.get("titel"), a.get("betrag"), a.get("quelle"), a.get("vorgang")
            else:
                t = a[0] if len(a) > 0 else ""
                b = a[1] if len(a) > 1 else None
                q = a[2] if len(a) > 2 else ""
                v = a[3] if len(a) > 3 else None
            add("Anlage V, Ausblick", t, f"{t} {q}", v, betrag=b, summe="ausblick")
    return out


def pruefe(D):
    S = stellen(D)
    fehler, warn = [], []
    alle = {k for s in S for k in s["vorgang"]}

    # 1. Nummer im Titel, aber keine passende Kennung am Eintrag
    genannt = {}
    for s in S:
        for k in set(NR.findall(s["text"])) | {k for k in alle if k in s["text"]}:
            genannt.setdefault(k, []).append(s)
    for k, ss in genannt.items():
        ohne = [s for s in ss if k not in s["vorgang"]]
        if ohne and (len(ss) > 1 or k in alle):
            for s in ohne:
                fehler.append(f"{k}: „{s['titel']}“ ({s['wo']}) nennt den Vorgang, trägt aber nicht die Kennung "
                              f"\"vorgang\": \"{k}\". Kennung ergänzen und Inhalt mit den anderen Stellen abgleichen.")

    # Gruppen je Kennung
    G = {}
    for s in S:
        for k in s["vorgang"]:
            G.setdefault(k, []).append(s)

    for k, ss in sorted(G.items()):
        # 2. Status
        ph = {s["phase"] for s in ss if s["phase"]}
        if "nicht versendet" in ph and ph & {"versendet", "bezahlt"}:
            det = "; ".join(f"{s['wo']}: {s['phase']}" for s in ss if s["phase"])
            fehler.append(f"{k}: Status passt nicht zusammen ({det}). Alle Stellen auf denselben Stand bringen.")
        if "bezahlt" in ph:
            for s in ss:
                if s["erledigt"] is False and s["wo"].startswith("Offene Punkte"):
                    warn.append(f"{k}: laut Mietkonto bezahlt, aber der offene Punkt „{s['titel']}“ ist nicht erledigt.")

        # 3. Beträge
        ford = [s["summe"] for s in ss if isinstance(s["summe"], (int, float))]
        ausb = [s["betrag"] for s in ss if s["summe"] == "ausblick" and isinstance(s["betrag"], (int, float))]
        soll = round(sum(ford), 2) if ford else None
        if soll is not None and ausb and abs(sum(ausb) - soll) > 0.01:
            fehler.append(f"{k}: Forderungen im Mietkonto zusammen {de(soll)}, Ausblick Anlage V {de(sum(ausb))}.")
        if soll is None and ausb:
            soll = round(sum(ausb), 2)
        if soll is not None:
            for s in ss:
                if s["summe"] is not None:
                    continue
                kand = [s["betrag"]] if isinstance(s["betrag"], (int, float)) else euro(s["titel"])
                if kand and all(abs(x - soll) > 0.01 for x in kand):
                    fehler.append(f"{k}: „{s['titel']}“ ({s['wo']}) nennt {de(max(kand))}, "
                                  f"die Forderungen ergeben {de(soll)}.")
        if len(ss) == 1:
            warn.append(f"{k}: steht nur an einer Stelle ({ss[0]['wo']}). Prüfen, ob Korrespondenz, Mietkonto "
                        f"oder Anlage V den Vorgang auch brauchen.")
    return S, G, fehler, warn


def datumsfelder(D, fehler):
    """Datumsfelder, aus denen das Dashboard Tage rechnet, müssen reine Daten JJJJ-MM-TT sein."""
    import re
    rx = re.compile(r"^\d{4}-\d{2}-\d{2}$")
    if not rx.match(str(D.get("stand", ""))):
        fehler.append(f"stand muss JJJJ-MM-TT sein (ohne Uhrzeit), ist: {D.get('stand')!r} – sonst zeigt das Dashboard „in NaN Tagen“.")
    for o in D.get("objekte", []):
        for a in o.get("aufgaben", []):
            if a.get("faellig") and not rx.match(str(a["faellig"])):
                fehler.append(f"Aufgabe {a.get('id')}: faellig {a['faellig']!r} ist kein Datum JJJJ-MM-TT.")
        for fr in o.get("fristen", []):
            if fr.get("datum") and not rx.match(str(fr["datum"])):
                fehler.append(f"Frist {fr.get('id')}: datum {fr['datum']!r} ist kein Datum JJJJ-MM-TT.")


def doppelungen(D, fehler, warn):
    """Ein Vorgang, ein Punkt: offene Punkte duerfen sich nicht doppeln."""
    import re, difflib
    def norm(t):
        t = re.sub(r"\(.*?\)", " ", str(t).lower())
        t = re.sub(r"[^a-zäöüß0-9 ]", " ", t)
        stop = {"der","die","das","und","an","auf","zu","fuer","für","mit","von","im","in","den","dem","ein","eine"}
        return " ".join(w for w in t.split() if w not in stop)
    for o in D.get("objekte", []):
        offen = [("Aufgabe", a) for a in o.get("aufgaben", []) if a.get("status") != "erledigt"]
        offen += [("WEG-Beschluss", dict(b, titel=f"{b.get('top','')} {b.get('titel','')}")) for b in (o.get("weg") or {}).get("beschluesse", []) if b.get("status") != "erledigt" and b.get("zustaendig") == "ich"]
        seen = {}
        for art, x in offen:
            vs = x.get("vorgang")
            for v in (vs if isinstance(vs, list) else [vs] if vs else []):
                key = (v, x.get("zustaendig"))
                if key in seen:
                    fehler.append(f"Doppelter Punkt: „{seen[key]}“ und „{x.get('titel')}“ gehören zu Vorgang {v} und haben dieselbe Zuständigkeit – zu einem Punkt zusammenführen.")
                else:
                    seen[key] = x.get("titel")
        for i in range(len(offen)):
            for j in range(i + 1, len(offen)):
                a, b = offen[i][1], offen[j][1]
                ta, tb = norm(a.get("titel")), norm(b.get("titel"))
                wa = {w[:6] for w in ta.split() if len(w) > 5}
                wb = {w[:6] for w in tb.split() if len(w) > 5}
                gemeinsam = wa & wb
                if difflib.SequenceMatcher(None, ta, tb).ratio() > 0.7 or len(gemeinsam) >= 2:
                    warn.append(f"Möglicherweise doppelt: „{a.get('titel')}“ / „{b.get('titel')}“ – prüfen und ggf. zusammenführen.")
        erledigt = [a for a in o.get("aufgaben", []) if a.get("status") == "erledigt"]
        generisch = {"zahlun", "rechnu", "abwart", "einhol", "nachfr", "anrufe", "besorg", "prüfen", "klären", "antwor", "termin", "eingeg"}
        for _, a in offen:
            ta = norm(a.get("titel")); wa = {w[:6] for w in ta.split() if len(w) > 5}
            for b in erledigt:
                tb = norm(b.get("titel")); wb = {w[:6] for w in tb.split() if len(w) > 5}
                gem = (wa & wb) - generisch
                if (a.get("mieter") and a.get("mieter") == b.get("mieter") and gem) or len(gem) >= 2 or difflib.SequenceMatcher(None, ta, tb).ratio() > 0.7:
                    warn.append(f"Neuer Punkt „{a.get('titel')}“ ähnelt dem erledigten „{b.get('titel')}“ (erledigt {b.get('erledigt_am','')}) – prüfen, ob das schon erledigt ist (Unterlagen in der Ablage ansehen).")


def zahlungseingaenge(D, fehler, warn):
    """Bezahlt = in jedem Bericht nachgezogen.

    Steht eine Forderung im Mietkonto auf „bezahlt“, muss der Eingang in allen
    Berichten stehen, die ihn zeigen:
      1. Mietkonto: Einnahme in `posten` mit der Kennung als viertem Element
         (["Titel", Betrag, "ein", "<Kennung>"]), Summe = bezahlte Forderungen.
      2. Anlage V: Kennung in `einnahmen` (nicht mehr in `ausblick`), gleiche Summe.
      3. Betriebskosten: Eintrag mit der Kennung in `nk.laufend` hat
         `forderung_status` „bezahlt“.
      4. Korrespondenz und offene Punkte zur Kennung sind erledigt.
    Umgekehrt: Steht ein Bericht schon auf „bezahlt“, die Forderung aber nicht,
    ist der Eingang nur halb nachgezogen.
    """
    E = D.get("ergebnisse", {})
    ford, ein = {}, {}
    for m in (E.get("monat") or {}).get("eintraege", []):
        for f in m.get("forderungen", []) or []:
            for k in kennungen(f.get("vorgang")):
                ford.setdefault(k, []).append(f)
        for po in m.get("posten", []) or []:
            if len(po) > 3 and po[2] == "ein":
                for k in kennungen(po[3]):
                    ein[k] = round(ein.get(k, 0) + float(po[1]), 2)
    av_ein, av_aus = {}, {}
    for p in (E.get("anlagev") or {}).get("prognose", []) or []:
        for z in p.get("einnahmen", []) or []:
            if len(z) > 3:
                for k in kennungen(z[3]):
                    av_ein[k] = round(av_ein.get(k, 0) + float(z[1]), 2)
        for z in p.get("ausblick", []) or []:
            k3 = z.get("vorgang") if isinstance(z, dict) else (z[3] if len(z) > 3 else None)
            b = z.get("betrag") if isinstance(z, dict) else z[1]
            for k in kennungen(k3):
                av_aus[k] = round(av_aus.get(k, 0) + float(b or 0), 2)
    nk = {}
    for n in (E.get("nk") or {}).get("laufend", []) or []:
        for k in kennungen(n.get("vorgang")):
            nk[k] = n

    for k, fs in sorted(ford.items()):
        bez = [f for f in fs if f.get("status") == "bezahlt"]
        if not bez:
            if nk.get(k, {}).get("forderung_status") == "bezahlt" or k in av_ein or k in ein:
                fehler.append(f"{k}: Ein Bericht zeigt den Eingang schon (Betriebskosten, Anlage V oder Mietkonto-Einnahme), "
                              f"die Forderung im Mietkonto steht aber noch nicht auf „bezahlt“. Alle Stellen auf denselben Stand bringen.")
            continue
        if len(bez) < len(fs):
            warn.append(f"{k}: nur ein Teil der Forderungen ist bezahlt ({len(bez)} von {len(fs)}). Prüfen, ob die Rechnung vollständig beglichen ist.")
        summe = round(sum(float(f.get("betrag") or 0) for f in bez), 2)
        if k not in ein:
            fehler.append(f"{k}: Forderung bezahlt ({de(summe)}), aber im Mietkonto fehlt die Einnahme. Im Monat des Zahlungseingangs "
                          f"je Position einen Posten [\"Titel\", Betrag, \"ein\", \"{k}\"] ergänzen (Buchungstag aus dem Kontoauszug).")
        elif abs(ein[k] - summe) > 0.01:
            fehler.append(f"{k}: Mietkonto-Einnahmen {de(ein[k])}, bezahlte Forderungen {de(summe)}.")
        if k in av_aus:
            fehler.append(f"{k}: bezahlt, steht in der Anlage V aber noch im Ausblick ({de(av_aus[k])}). In die Einnahmen des Zahlungsjahres verschieben.")
        if k not in av_ein:
            fehler.append(f"{k}: bezahlt, fehlt aber in den Einnahmen der Anlage V (Kennung als viertes Element).")
        elif abs(av_ein[k] - summe) > 0.01:
            fehler.append(f"{k}: Anlage V Einnahmen {de(av_ein[k])}, bezahlte Forderungen {de(summe)}.")
        if k in nk and nk[k].get("forderung_status") != "bezahlt":
            fehler.append(f"{k}: bezahlt, im Bericht Betriebskosten steht die Forderung aber auf „{nk[k].get('forderung_status')}“. Auf „bezahlt“ setzen.")
        for e in (E.get("entwuerfe") or {}).get("eintraege", []):
            if k in kennungen(e.get("vorgang")) and (e.get("offen") or "entwurf" in str(e.get("status", "")).lower()):
                warn.append(f"{k}: bezahlt, aber die Korrespondenz „{e.get('titel')}“ ist noch offen.")


def seite_pruefen(pfad, fehler, warn):
    """Fertige Seite: Skripte auf Syntaxfehler prüfen (sonst bleibt das Dashboard leer)."""
    import shutil, subprocess, tempfile
    try:
        h = open(pfad, encoding="utf-8").read()
    except OSError as e:
        fehler.append(f"Seite {pfad} nicht lesbar: {e}")
        return
    if '<script id="data" type="application/json">' not in h:
        fehler.append("Seite: Datenblock <script id=\"data\"> fehlt.")
    else:
        try:
            json.loads(re.search(r'<script id="data" type="application/json">(.*?)</script>', h, re.S).group(1))
        except Exception as e:  # noqa: BLE001
            fehler.append(f"Seite: Datenblock ist kein gültiges JSON ({e}).")
    js = [m.group(1) for m in re.finditer(r'<script(?![^>]*type="application/(?:json|ld\+json)")[^>]*>(.*?)</script>', h, re.S)]
    node = shutil.which("node")
    if not node:
        warn.append("Seite: Node.js fehlt, Skripte nicht geprüft. Vor dem Veröffentlichen die Seite einmal öffnen und prüfen, dass sie nicht leer ist.")
        return
    for i, code in enumerate(js, 1):
        with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False, encoding="utf-8") as f:
            f.write(code)
        r = subprocess.run([node, "--check", f.name], capture_output=True, text=True)
        if r.returncode != 0:
            zeile = next((l for l in r.stderr.splitlines() if "Error" in l), r.stderr.strip()[:200])
            fehler.append(f"Seite: Skript {i} hat einen Syntaxfehler ({zeile}). Das Dashboard bliebe leer – Vorlage prüfen, nicht veröffentlichen.")


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    try:
        D = lade(argv[1])
    except Exception as e:  # noqa: BLE001
        print(f"Datei nicht lesbar: {e}")
        return 2
    S, G, fehler, warn = pruefe(D)
    datumsfelder(D, fehler)
    doppelungen(D, fehler, warn)
    zahlungseingaenge(D, fehler, warn)
    if "--html" in argv and argv.index("--html") + 1 < len(argv):
        seite_pruefen(argv[argv.index("--html") + 1], fehler, warn)
    if "--liste" in argv:
        for k, ss in sorted(G.items()):
            print(f"\nVorgang {k}")
            for s in ss:
                print(f"  – {s['wo']}: {s['titel']}" + (f" [{s['phase']}]" if s["phase"] else ""))
    print(f"\n{len(G)} Vorgänge geprüft.")
    for w in warn:
        print("Hinweis: " + w)
    for f in fehler:
        print("FEHLER: " + f)
    if fehler:
        print(f"\n{len(fehler)} Fehler – Dashboard so nicht veröffentlichen. Erst alle Stellen nachziehen.")
        return 1
    print("In Ordnung – alle Stellen je Vorgang passen zusammen.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
