#!/usr/bin/env python3
"""Una sola `url` para la entidad del Dr. David Lazo Pérez en toda la red.

Cada nodo Physician/Person con @id https://cirugiatoracica.cl/#david-lazo debe
declarar "url": "https://cirugiatoracica.cl/perfil" (decisión del 5-dic-2026).
Edita solo ese valor dentro del JSON-LD, sin reformatear el bloque.
Correr tras regenerar páginas desde _design/ (los generadores traen otras url).
`audit.py` falla si alguna página declara otra.

Uso: python3 scripts/entidad.py [--check]
"""
import re
import sys
from pathlib import Path

DIST = Path(__file__).resolve().parent.parent / "dist"
ID = '"https://cirugiatoracica.cl/#david-lazo"'
URL = "https://cirugiatoracica.cl/perfil"
BLOQUE = re.compile(r'(<script[^>]*application/ld\+json[^>]*>)(.*?)(</script>)', re.S)


def objeto(texto, i):
    """(inicio, fin) del objeto JSON que contiene la posición i."""
    prof, a = 0, i
    while a > 0:
        a -= 1
        c = texto[a]
        if c == '}':
            prof += 1
        elif c == '{':
            if prof == 0:
                break
            prof -= 1
    prof, b = 0, a
    en_str = False
    while b < len(texto):
        c = texto[b]
        if en_str:
            if c == '\\':
                b += 1
            elif c == '"':
                en_str = False
        elif c == '"':
            en_str = True
        elif c == '{':
            prof += 1
        elif c == '}':
            prof -= 1
            if prof == 0:
                return a, b + 1
        b += 1
    return a, len(texto)


def fijar_url(js):
    salida, pos = [], 0
    for m in re.finditer(r'"@id"\s*:\s*' + re.escape(ID), js):
        if m.start() < pos:
            continue
        a, b = objeto(js, m.start())
        obj = js[a:b]
        if not re.search(r'"@type"\s*:\s*(\[[^\]]*)?"(Physician|Person)"', obj):
            continue
        # "url" de primer nivel del objeto
        prof, en_str, k, nuevo = 0, False, 0, None
        while k < len(obj):
            c = obj[k]
            if en_str:
                if c == '\\':
                    k += 1
                elif c == '"':
                    en_str = False
            elif c in '{[':
                prof += 1
            elif c in '}]':
                prof -= 1
            elif c == '"':
                if prof == 1:
                    mm = re.match(r'"url"\s*:\s*"([^"]*)"', obj[k:])
                    if mm:
                        nuevo = obj[:k] + f'"url": "{URL}"' + obj[k + mm.end():]
                        break
                en_str = True
            k += 1
        if nuevo is not None and nuevo != obj:
            salida.append(js[pos:a] + nuevo)
            pos = b
    salida.append(js[pos:])
    return "".join(salida)


def procesar(check=False):
    cambios = []
    for ruta in sorted(DIST.glob("*/**/*.html")):
        texto = ruta.read_text(encoding="utf-8")
        nuevo = BLOQUE.sub(lambda m: m.group(1) + fijar_url(m.group(2)) + m.group(3), texto)
        if nuevo != texto:
            cambios.append(ruta.relative_to(DIST).as_posix())
            if not check:
                ruta.write_text(nuevo, encoding="utf-8")
    return cambios


if __name__ == "__main__":
    check = "--check" in sys.argv
    c = procesar(check)
    for r in c:
        print(("  ✗ url de la entidad distinta de /perfil: " if check else "  ✓ ") + r)
    print(f"{len(c)} {'desfases' if check else 'páginas actualizadas'}")
    sys.exit(1 if (check and c) else 0)
