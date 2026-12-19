#!/usr/bin/env python3
"""Medidas intrínsecas (width/height) en cada <img> de dist/.

Sin width y height el navegador no reserva el espacio de la imagen y el texto
salta cuando termina de cargar (CLS, Core Web Vitals). Este script agrega a cada
<img> que no los trae el ancho y alto reales del archivo (leídos con Pillow) e
inserta una vez por página, antes de </head>, la regla

    <style id="medidas">:where(img[width][height]){height:auto}</style>

que deja el alto en automático: el navegador usa la proporción para reservar el
espacio, pero la imagen se ve igual que antes (cualquier estilo propio que fije
el alto gana, porque :where() no suma especificidad).

Resuelve rutas relativas, absolutas desde la raíz del dominio y URLs absolutas a
los dominios propios (https://rats.cl/…, https://cirugiatoracica.cl/…).

Idempotente. Correr después de regenerar páginas desde _design/ (opérculo, firma
de rats): los generadores no incluyen las medidas. `audit.py` falla si un <img>
no las trae.

Uso: python3 scripts/medidas.py [--check]
"""
import re
import sys
from pathlib import Path
from urllib.parse import urlparse, unquote

RAIZ = Path(__file__).resolve().parent.parent
DIST = RAIZ / "dist"
DOMINIOS = {
    "cirugiatoracica.cl": "cirugiatoracica",
    "hiperhidrosis.cl": "hiperhidrosis",
    "cancerpulmonar.cl": "cancerpulmonar",
    "broncoscopia.cl": "broncoscopia",
    "rats.cl": "rats",
    "videotoracoscopia.cl": "videotoracoscopia",
}
ESTILO = '<style id="medidas">:where(img[width][height]){height:auto}</style>'
IMG = re.compile(r"<img\b[^>]*>", re.I)

_cache = {}


def _tiene_medidas(tag):
    return bool(re.search(r"\swidth\s*=", tag, re.I) and re.search(r"\sheight\s*=", tag, re.I))


def _archivo(pagina, src):
    u = urlparse(src)
    if u.scheme in ("http", "https"):
        dom = DOMINIOS.get(u.netloc.lower().removeprefix("www."))
        if not dom:
            return None
        return DIST / dom / unquote(u.path).lstrip("/")
    if u.scheme or src.startswith("data:"):
        return None
    dominio = pagina.relative_to(DIST).parts[0]
    if src.startswith("/"):
        return DIST / dominio / unquote(u.path).lstrip("/")
    return (pagina.parent / unquote(u.path)).resolve()


def _medidas(ruta):
    if ruta not in _cache:
        try:
            from PIL import Image
            with Image.open(ruta) as im:
                _cache[ruta] = im.size
        except Exception:  # noqa: BLE001
            _cache[ruta] = None
    return _cache[ruta]


def procesar(check=False):
    """Devuelve las páginas con algún <img> sin medidas (y las corrige si no es check)."""
    cambios = []
    for pagina in sorted(DIST.glob("*/**/*.html")):
        texto = pagina.read_text(encoding="utf-8")
        faltan = [t for t in IMG.findall(texto) if not _tiene_medidas(t)]
        if not faltan:
            continue
        rel = pagina.relative_to(DIST).as_posix()
        if check:
            cambios.append(f"{rel} ({len(faltan)} img)")
            continue

        sin_resolver = []

        def poner(m):
            tag = m.group(0)
            if _tiene_medidas(tag):
                return tag
            s = re.search(r'\ssrc\s*=\s*["\']([^"\']+)["\']', tag, re.I)
            ruta = _archivo(pagina, s.group(1)) if s else None
            wh = _medidas(ruta) if ruta else None
            if not wh:
                sin_resolver.append(s.group(1) if s else tag[:60])
                return tag
            return re.sub(r"^<img\b", f'<img width="{wh[0]}" height="{wh[1]}"', tag, flags=re.I)

        nuevo = IMG.sub(poner, texto)
        if ESTILO not in nuevo:
            i = nuevo.find("</head>")
            if i >= 0:
                nuevo = nuevo[:i] + ESTILO + "\n" + nuevo[i:]
        if nuevo != texto:
            pagina.write_text(nuevo, encoding="utf-8")
            cambios.append(rel)
        for s in sin_resolver:
            print(f"  ! {rel}: no pude leer {s}")
    return cambios


if __name__ == "__main__":
    check = "--check" in sys.argv
    c = procesar(check)
    for r in c:
        print(("  ✗ img sin width/height: " if check else "  ✓ ") + r)
    print(f"{len(c)} {'páginas con img sin medidas' if check else 'páginas actualizadas'}")
    sys.exit(1 if (check and c) else 0)
