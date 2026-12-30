#!/usr/bin/env python3
"""Freigabe-Prüfung für das HusKI-Plugin. Läuft vor jedem Hochladen (git pre-push) und auf GitHub.

Bricht mit Exit-Code 1 ab, wenn etwas nicht stimmt. Dann wird nicht hochgeladen.
Prüft:
  1. Versionen in plugin.json und marketplace.json gleich
  2. Dashboard-Vorlage: Versionskennung, Beispieldaten gültiges JSON, alle Skripte syntaktisch korrekt (Node.js)
  3. Dashboard-Vorlage im Browser: Seite startet ohne Fehler und zeigt Inhalte (Computer und Handy), falls Playwright da ist
  4. Datenprüfung (dashboard_check.py) mit den Beispieldaten der Vorlage
  5. Python-Skripte kompilierbar
  6. Datenschutz: keine echten Namen, Objektdaten oder Kontonummern im öffentlichen Plugin
Aufruf: python3 pruefung/release_check.py
"""
import json, os, re, shutil, subprocess, sys, tempfile, py_compile, glob

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PLUGIN = os.path.join(ROOT, "plugins", "huski")
fehler, hinweise = [], []

def lies(p):
    with open(p, encoding="utf-8") as f:
        return f.read()

# 1 Versionen
pv = json.loads(lies(os.path.join(PLUGIN, ".claude-plugin", "plugin.json")))["version"]
mk = json.loads(lies(os.path.join(ROOT, ".claude-plugin", "marketplace.json")))
mv = [p.get("version") for p in mk.get("plugins", []) if p.get("name") == "huski"]
if mv and mv[0] != pv:
    fehler.append(f"Version: plugin.json {pv}, marketplace.json {mv[0]}")

# 2 Vorlage
vorlage = lies(os.path.join(PLUGIN, "templates", "dashboard-vorlage.md"))
m = re.search(r"~~~~html\n(.*?)\n~~~~", vorlage, re.S)
if not m:
    fehler.append("Vorlage: HTML-Block ~~~~html fehlt")
    html = ""
else:
    html = m.group(1)
if html and not re.search(r'<meta name="huski-vorlage" content="[\d.]+">', html):
    fehler.append("Vorlage: <meta name=\"huski-vorlage\"> fehlt")
dm = re.search(r'<script id="data" type="application/json">(.*?)</script>', html, re.S)
beispiel = None
if not dm:
    fehler.append("Vorlage: Datenblock fehlt")
else:
    try:
        beispiel = json.loads(dm.group(1))
    except Exception as e:  # noqa: BLE001
        fehler.append(f"Vorlage: Beispieldaten kein gültiges JSON ({e})")
node = shutil.which("node")
skripte = [x.group(1) for x in re.finditer(r'<script(?![^>]*type="application/(?:json|ld\+json)")[^>]*>(.*?)</script>', html, re.S)]
if not node:
    fehler.append("Node.js fehlt: Skripte der Vorlage können nicht geprüft werden")
else:
    for i, code in enumerate(skripte, 1):
        with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False, encoding="utf-8") as f:
            f.write(code)
        r = subprocess.run([node, "--check", f.name], capture_output=True, text=True)
        if r.returncode:
            z = next((l for l in r.stderr.splitlines() if "Error" in l), r.stderr[:200])
            fehler.append(f"Vorlage: Skript {i} hat einen Syntaxfehler: {z}")

# 3 Browser
if html and not fehler:
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        hinweise.append("Playwright fehlt: Browsertest übersprungen")
    else:
        tmp = os.path.join(tempfile.mkdtemp(), "dashboard.html")
        with open(tmp, "w", encoding="utf-8") as f:
            f.write(html)
        chrome = next((c for c in ["/usr/bin/google-chrome", "/usr/bin/chromium"] if os.path.exists(c)), None)
        with sync_playwright() as p:
            b = p.chromium.launch(**({"executable_path": chrome} if chrome else {}))
            for w, h in [(1440, 900), (390, 844)]:
                pg = b.new_page(viewport={"width": w, "height": h})
                err = []
                pg.on("pageerror", lambda e, err=err: err.append(str(e)))
                pg.goto("file://" + tmp)
                pg.wait_for_timeout(1500)
                n = len(pg.inner_text("body"))
                if err:
                    fehler.append(f"Browser {w}px: Skriptfehler: {err[0][:160]}")
                if n < 500:
                    fehler.append(f"Browser {w}px: Seite fast leer ({n} Zeichen Text)")
                pg.close()
            b.close()

# 4 Datenprüfung mit Beispieldaten
if beispiel is not None:
    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False, encoding="utf-8") as f:
        json.dump(beispiel, f, ensure_ascii=False)
    r = subprocess.run([sys.executable, os.path.join(PLUGIN, "scripts", "dashboard_check.py"), f.name], capture_output=True, text=True)
    if r.returncode == 1:
        fehler += ["Beispieldaten: " + l[8:] for l in r.stdout.splitlines() if l.startswith("FEHLER:")]
    elif r.returncode:
        fehler.append("dashboard_check.py lief nicht: " + (r.stdout + r.stderr)[-200:])

# 5 Python
for py in glob.glob(os.path.join(ROOT, "**", "*.py"), recursive=True):
    try:
        py_compile.compile(py, doraise=True)
    except py_compile.PyCompileError as e:
        fehler.append(f"Python: {os.path.relpath(py, ROOT)}: {e.msg[:160]}")

# 6 Datenschutz
VERBOTEN = re.compile(r"Constantin|Tormod|Gasborn|\bGB23\b|\bDE\d{2}(?: ?\d{4}){4} ?\d{2}\b")
for f in glob.glob(os.path.join(PLUGIN, "**", "*"), recursive=True):
    if os.path.isfile(f) and f.endswith((".md", ".py", ".json", ".html", ".txt", ".js")):
        for nr, zeile in enumerate(lies(f).splitlines(), 1):
            t = VERBOTEN.search(zeile)
            if t:
                fehler.append(f"Datenschutz: {os.path.relpath(f, ROOT)}:{nr} enthält „{t.group(0)}“")

print(f"HusKI-Freigabeprüfung, Plugin {pv}")
for h in hinweise:
    print("Hinweis: " + h)
for e in fehler:
    print("FEHLER: " + e)
if fehler:
    print(f"\n{len(fehler)} Fehler – NICHT hochladen.")
    sys.exit(1)
print("Alles in Ordnung – Freigabe möglich.")
