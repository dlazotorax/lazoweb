#!/usr/bin/env python3
"""Canal de YouTube del Dr. David Lazo Pérez junto a su Instagram en toda la red.

Canal verificado el 7-dic-2026: «Dr. David Lazo Pérez», @david-lazo-torax,
ID UCqKkHl260shRfs6qyiD4jLg (aloja los Shorts que ya incrusta rats.cl).

- JSON-LD: añade la URL del canal a `sameAs` justo después del Instagram personal.
- Visible: clona cada enlace al Instagram personal y lo deja a su lado como
  enlace a YouTube (misma clase y estilo, icono de YouTube).

Idempotente. Correr tras regenerar páginas desde _design/ (los generadores no
lo traen). `audit.py` falla si una página tiene el Instagram sin el YouTube.

Uso: python3 scripts/youtube.py [--check]
"""
import re
import sys
from pathlib import Path

DIST = Path(__file__).resolve().parent.parent / "dist"
IG = "https://www.instagram.com/dr.david.lazo.p/"
YT = "https://www.youtube.com/@david-lazo-torax"

SAMEAS = re.compile(r'\n([ \t]*)"' + re.escape(IG) + r'"(,?)\n')
ANCLA = re.compile(r'<a [^>]*href="' + re.escape(IG) + r'"[^>]*>.*?</a>', re.S)

# Iconos: trazo (como el de Instagram en esas plantillas) y relleno (/links).
YT_TRAZO = ('<path d="M22.5 6.4a2.8 2.8 0 0 0-2-2C18.7 4 12 4 12 4s-6.7 0-8.5.4a2.8 2.8 0 0 0-2 2'
            'A29 29 0 0 0 1 12a29 29 0 0 0 .5 5.6 2.8 2.8 0 0 0 2 2c1.8.4 8.5.4 8.5.4s6.7 0 8.5-.4'
            'a2.8 2.8 0 0 0 2-2A29 29 0 0 0 23 12a29 29 0 0 0-.5-5.6z"/>'
            '<polygon points="9.8 15.3 15.5 12 9.8 8.7 9.8 15.3"/>')
YT_RELLENO = ('<path d="M23.5 6.2a3 3 0 0 0-2.1-2.1C19.5 3.6 12 3.6 12 3.6s-7.5 0-9.4.5A3 3 0 0 0 .5 6.2'
              'C0 8.1 0 12 0 12s0 3.9.5 5.8a3 3 0 0 0 2.1 2.1c1.9.5 9.4.5 9.4.5s7.5 0 9.4-.5'
              'a3 3 0 0 0 2.1-2.1c.5-1.9.5-5.8.5-5.8s0-3.9-.5-5.8zM9.6 15.6V8.4l6.2 3.6-6.2 3.6z"/>')


def clonar(ancla):
    nuevo = ancla.replace(IG, YT)
    nuevo = nuevo.replace("@dr.david.lazo.p", "@david-lazo-torax")
    nuevo = nuevo.replace("Instagram", "YouTube")
    m = re.search(r'(<svg[^>]*>)(.*?)(</svg>)', nuevo, re.S)
    if m:
        relleno = 'fill="currentColor"' in m.group(1)
        nuevo = nuevo[:m.start(2)] + (YT_RELLENO if relleno else YT_TRAZO) + nuevo[m.end(2):]
    return nuevo


def arreglar(s):
    if YT not in s:
        s = SAMEAS.sub(lambda m: f'\n{m.group(1)}"{IG}",\n{m.group(1)}"{YT}"{m.group(2)}\n', s)

    def sustituir(m):
        ancla = m.group(0)
        sigue = s[m.end():m.end() + 400]
        # Ya clonado: el siguiente <a> apunta al canal.
        prox = re.match(r'\s*<a [^>]*href="([^"]+)"', sigue)
        if prox and prox.group(1) == YT:
            return ancla
        sep = re.search(r'\n[ \t]*$', s[:m.start()])
        return ancla + (sep.group(0) if sep else "") + clonar(ancla)

    return ANCLA.sub(sustituir, s)


def procesar(check=False):
    malos = []
    for p in sorted(DIST.rglob("*.html")):
        s = p.read_text(encoding="utf-8")
        if IG not in s:
            continue
        nuevo = arreglar(s)
        if nuevo != s:
            malos.append(str(p.relative_to(DIST)))
            if not check:
                p.write_text(nuevo, encoding="utf-8")
    return malos


if __name__ == "__main__":
    check = "--check" in sys.argv
    r = procesar(check)
    for x in r:
        print(("FALTA " if check else "ok ") + x)
    print(f"{len(r)} página(s) {'sin YouTube' if check else 'actualizadas'}")
    sys.exit(1 if (check and r) else 0)
