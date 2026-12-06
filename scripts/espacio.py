#!/usr/bin/env python3
"""Hoja de espaciado compartida de rats.cl (/espacio.css).

Inserta <link rel="stylesheet" href="/espacio.css"> justo antes de </head> en cada
HTML de dist/rats/. La hoja cambia solo espacios (márgenes, rellenos, interlineado,
filetes entre secciones); paleta, tipografía y contenido quedan como están.

Idempotente. Correr después de regenerar cualquier página de rats con los scripts de
_design/ (opérculo, ICG, resecciones, esofagectomía, mediastino): esos generadores no
lo incluyen. `audit.py` falla si una página de rats no tiene el enlace.

Uso: python3 scripts/espacio.py [--check]
"""
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
RATS = RAIZ / "dist" / "rats"
LINK = '<link rel="stylesheet" href="/espacio.css">'


def procesar(check=False):
    cambios = []
    for ruta in sorted(RATS.glob("**/*.html")):
        texto = ruta.read_text(encoding="utf-8")
        if LINK in texto:
            continue
        i = texto.find("</head>")
        if i < 0:
            continue
        cambios.append(ruta.relative_to(RATS).as_posix())
        if not check:
            ruta.write_text(texto[:i] + LINK + "\n" + texto[i:], encoding="utf-8")
    return cambios


if __name__ == "__main__":
    check = "--check" in sys.argv
    c = procesar(check)
    for r in c:
        print(("  ✗ sin /espacio.css: " if check else "  ✓ ") + r)
    print(f"{len(c)} {'páginas sin enlace' if check else 'páginas actualizadas'}")
    sys.exit(1 if (check and c) else 0)
