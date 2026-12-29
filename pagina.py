# Genera la portada (index.html) a partir del archivo Packages.
from html import escape
from urllib.parse import quote

URL = "https://nachoanduaga7-lab.github.io/cydia-repo/"
NOMBRE = "Mi Repo"
CYDIA = "cydia://url/https://cydia.saurik.com/api/share#?source=" + URL

paquetes = {}
for bloque in open("Packages", encoding="utf-8").read().split("\n\n"):
    d = {}
    for linea in bloque.splitlines():
        if linea[:1] not in (" ", "\t") and ":" in linea:
            k, v = linea.split(":", 1)
            d[k] = v.strip()
    if d.get("Package"):
        paquetes.setdefault(d["Package"], d)

items = ""
for p in sorted(paquetes.values(), key=lambda d: d.get("Name", d["Package"]).lower()):
    items += '<li><b>%s</b> <small>%s</small><br>%s<br><a href="cydia://package/%s">Ver en Cydia</a></li>\n' % (
        escape(p.get("Name", p["Package"])), escape(p.get("Version", "")),
        escape(p.get("Description", "")), quote(p["Package"]))
if not items:
    items = "<li>Todavía no hay paquetes publicados.</li>"

open("index.html", "w", encoding="utf-8").write("""<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%s</title>
<style>
body{font-family:Helvetica,Arial,sans-serif;background:#efeff4;color:#222;margin:0;padding:24px}
.c{max-width:640px;margin:0 auto}
.b{display:block;background:#7a4a1e;color:#fff;text-align:center;text-decoration:none;font-size:20px;padding:16px;border-radius:8px}
.u{background:#fff;padding:12px;word-wrap:break-word;border-radius:8px}
ul{list-style:none;padding:0}
li{background:#fff;padding:16px;margin-bottom:10px;border-radius:8px;line-height:1.5}
small{color:#666}
</style></head><body><div class="c">
<h1>%s</h1>
<p>Utilidades para iPad 3 con jailbreak.</p>
<p><a class="b" href="%s">Agregar a Cydia</a></p>
<p>O agrega esta dirección a mano en Cydia:</p>
<p class="u">%s</p>
<h2>Paquetes</h2>
<ul>
%s</ul>
</div></body></html>
""" % (escape(NOMBRE), escape(NOMBRE), escape(CYDIA), URL, items))
