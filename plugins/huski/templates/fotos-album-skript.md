<!-- HusKI-Vorlage · Stand: 0.9.33 -->
# Vorlage: Skript für das Album „HusKI“ der Fotos-App

Dieses Skript schreibt die Einrichtung (bzw. jeder Lauf mit geladenem Plugin, wenn `_System/STAND.txt` älter ist) unverändert als `HusKI/_System/fotos_album.py` in die Ablage des Vermieters. Es liest die Fotos-Mediathek nur als Kopie und kopiert ausschließlich Bilder aus dem Album „HusKI“ in den Eingangsordner. Die Mediathek wird nicht verändert.

Inhalt der Datei (alles zwischen den Markierungen, ohne die Zeilen mit den drei Backticks):

```python
#!/usr/bin/env python3
# Stand: 0.9.33
"""HusKI: neue Bilder aus EINEM Album der Apple-Fotos-Mediathek nach _Eingang kopieren.

Liest nur das genannte Album (Standard „HusKI“), nie die übrige Mediathek.
Die Mediathek wird nicht verändert: Die Datenbank wird als Kopie gelesen,
Bilder werden nur kopiert (nie verschoben, nie gelöscht).

Aufruf (in der Shell auf dem Mac, z. B. device_bash):
  python3 fotos_album.py --bilder "$HOME/mnt/Pictures" \
      --ziel "$HOME/mnt/HusKI/<Objekt>/_Eingang" \
      --stand "$HOME/mnt/HusKI/fotos_stand.json" [--album HusKI]

Ohne --ziel wird nur aufgelistet (Testabruf).
Ausgabe: JSON mit album_gefunden, neu (Liste), uebersprungen, fehler.
"""
import argparse, glob, json, os, re, shutil, sqlite3, sys, tempfile
from datetime import datetime, timezone, timedelta

APPLE_EPOCH = 978307200  # 2001-01-01 in Unix-Sekunden


def mediathek_finden(bilder):
    libs = sorted(glob.glob(os.path.join(bilder, "*.photoslibrary")))
    return libs[0] if libs else None


def db_kopie(lib):
    tmp = tempfile.mkdtemp(prefix="huski_fotos_")
    for name in ("Photos.sqlite", "Photos.sqlite-wal", "Photos.sqlite-shm"):
        src = os.path.join(lib, "database", name)
        if os.path.exists(src):
            shutil.copy2(src, os.path.join(tmp, name))
    return tmp, sqlite3.connect(os.path.join(tmp, "Photos.sqlite"))


def album_bilder(con, album):
    q = lambda s, *a: con.execute(s, a).fetchall()
    alben = q("select Z_PK from ZGENERICALBUM where ZTITLE=? and ZTRASHEDSTATE=0 and ZKIND=2", album)
    if not alben:
        return None
    # Verknüpfungstabelle Album↔Bild heißt je nach macOS-Version z. B. Z_33ASSETS
    for (t,) in q("select name from sqlite_master where type='table'"):
        if not re.fullmatch(r"Z_\d+ASSETS", t):
            continue
        cols = [r[1] for r in q(f"pragma table_info({t})")]
        al = [c for c in cols if re.fullmatch(r"Z_\d+ALBUMS", c)]
        asx = [c for c in cols if re.fullmatch(r"Z_\d+ASSETS", c)]
        if al and asx:
            ids = ",".join(str(a[0]) for a in alben)
            return q(f"""select a.ZUUID, a.ZDIRECTORY, a.ZFILENAME, a.ZDATECREATED, a.ZADDEDDATE
                         from {t} j join ZASSET a on a.Z_PK = j.{asx[0]}
                         where j.{al[0]} in ({ids}) and a.ZTRASHEDSTATE = 0
                         order by a.ZADDEDDATE""")
    raise RuntimeError("Verknüpfungstabelle Album/Bild nicht gefunden (unbekannte Fotos-Version)")


def zeit(apple_sek):
    if apple_sek is None:
        return None
    return datetime.fromtimestamp(apple_sek + APPLE_EPOCH, tz=timezone.utc).astimezone()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--bilder", required=True, help="Ordner Bilder (enthält *.photoslibrary)")
    ap.add_argument("--album", default="HusKI")
    ap.add_argument("--ziel", help="Zielordner, meist <Objekt>/_Eingang; ohne: nur auflisten")
    ap.add_argument("--stand", help="JSON-Datei mit bereits übernommenen Bildern")
    a = ap.parse_args()

    out = {"album": a.album, "album_gefunden": False, "neu": [], "uebersprungen": 0, "fehler": []}
    lib = mediathek_finden(a.bilder)
    if not lib:
        out["fehler"].append("Keine Fotos-Mediathek im Ordner Bilder gefunden (Ordner nicht freigegeben?)")
        print(json.dumps(out, ensure_ascii=False)); return 1

    stand = {"uebernommen": []}
    if a.stand and os.path.exists(a.stand):
        with open(a.stand, encoding="utf-8") as f:
            stand = json.load(f)
    bekannt = set(stand.get("uebernommen", []))

    tmp, con = db_kopie(lib)
    try:
        rows = album_bilder(con, a.album)
    finally:
        con.close(); shutil.rmtree(tmp, ignore_errors=True)
    if rows is None:
        out["fehler"].append(f"Album „{a.album}“ gibt es in der Fotos-App nicht")
        print(json.dumps(out, ensure_ascii=False)); return 1
    out["album_gefunden"] = True
    out["im_album"] = len(rows)

    for uuid, d, fname, created, added in rows:
        if uuid in bekannt:
            out["uebersprungen"] += 1
            continue
        orig = os.path.join(lib, "originals", d or "", fname or "")
        vorschau = sorted(glob.glob(os.path.join(lib, "resources", "derivatives", d or "", uuid + "_1_*_c.jpeg")))
        t = zeit(created) or zeit(added)
        eintrag = {"uuid": uuid, "aufgenommen": t.strftime("%Y-%m-%d %H:%M") if t else None,
                   "original_lokal": os.path.exists(orig), "dateien": []}
        if a.ziel:
            os.makedirs(a.ziel, exist_ok=True)
            basis = f"{t.strftime('%Y-%m-%d') if t else 'ohne-datum'}_Foto_HusKI_{uuid[:8]}"
            quellen = []
            if os.path.exists(orig):
                quellen.append((orig, basis + os.path.splitext(fname)[1].lower()))
            if vorschau:  # JPEG-Vorschau: lesbar auch ohne HEIC-Unterstützung
                quellen.append((vorschau[-1], basis + "_vorschau.jpeg"))
            if not quellen:
                eintrag["hinweis"] = "Bild liegt nur in iCloud (nicht auf diesem Mac geladen)"
                out["fehler"].append(f"{uuid[:8]}: nur in iCloud, nicht kopiert")
                out["neu"].append(eintrag)
                continue  # nicht als übernommen merken – nächster Lauf versucht es erneut
            for src, name in quellen:
                dst = os.path.join(a.ziel, name)
                if not os.path.exists(dst):
                    shutil.copyfile(src, dst)   # ohne Rechte der schreibgeschützten Mediathek
                    os.chmod(dst, 0o644)
                eintrag["dateien"].append(dst)
            bekannt.add(uuid)
        out["neu"].append(eintrag)

    if a.ziel and a.stand:
        stand["uebernommen"] = sorted(bekannt)
        stand["zuletzt"] = datetime.now().astimezone().strftime("%Y-%m-%dT%H:%M")
        with open(a.stand, "w", encoding="utf-8") as f:
            json.dump(stand, f, ensure_ascii=False, indent=1)
    print(json.dumps(out, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
```
