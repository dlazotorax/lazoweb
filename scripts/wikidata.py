#!/usr/bin/env python3
"""Ítem de Wikidata del Dr. David Lazo Pérez en la red.

Ítem Q142391977 (publicado 5/6-dic-2026, aprobado por David). Publicación en
la red aprobada por David el 8-dic-2026: visible en /perfil y /cv, y en `sameAs`
de todos los nodos de persona.

- JSON-LD: añade la URL del ítem a cada `sameAs` que contiene el ORCID, justo
  después de él (solo nodos de persona; los `sameAs` de organizaciones no lo
  llevan).
- Visible: /perfil, tarjeta «Wikidata» junto a la de ORCID; /cv, a continuación
  del ORCID en la nota de identificadores.

Idempotente. Correr tras regenerar páginas desde _design/. `audit.py` falla si
falta en algún `sameAs` con ORCID o en /perfil y /cv.

Uso: python3 scripts/wikidata.py [--check]
"""
import re
import sys
from pathlib import Path

DIST = Path(__file__).resolve().parent.parent / "dist"
ORCID = "https://orcid.org/0009-0007-0806-6679"
WD = "https://www.wikidata.org/wiki/Q142391977"

SAMEAS = re.compile(r'"sameAs"\s*:\s*\[(.*?)\]', re.S)
LINEA_ORCID = re.compile(r'\n([ \t]*)"' + re.escape(ORCID) + r'"(,?)')

PERFIL = DIST / "cirugiatoracica" / "perfil.html"
CV = DIST / "cirugiatoracica" / "cv.html"

RUTA_ORCID = ('<a class="route" href="' + ORCID + '" target="_blank" rel="noopener me">'
              '<b>ORCID</b><span>0009-0007-0806-6679</span></a>')
RUTA_WD = ('<a class="route" href="' + WD + '" target="_blank" rel="noopener">'
           '<b>Wikidata</b><span>Q142391977</span></a>')

NOTA_ORCID = 'ORCID: <a href="' + ORCID + '" rel="noopener">0009-0007-0806-6679</a>.'
NOTA_WD = (NOTA_ORCID + ' Wikidata: <a href="' + WD + '" rel="noopener">Q142391977</a>.')


def sameas(s):
    def arreglar(m):
        bloque = m.group(0)
        if ORCID not in bloque or WD in bloque:
            return bloque
        return LINEA_ORCID.sub(lambda l: f'\n{l.group(1)}"{ORCID}",\n{l.group(1)}"{WD}"{l.group(2)}',
                               bloque, count=1)
    return SAMEAS.sub(arreglar, s)


def visible(p, s):
    if p == PERFIL and WD not in re.sub(r'<script[^>]*ld\+json.*?</script>', '', s, flags=re.S):
        m = re.search(r'\n([ \t]*)' + re.escape(RUTA_ORCID), s)
        if m:
            s = s[:m.end()] + f'\n{m.group(1)}' + RUTA_WD + s[m.end():]
    if p == CV and NOTA_WD not in s:
        s = s.replace(NOTA_ORCID, NOTA_WD, 1)
    return s


def procesar(check=False):
    malos = []
    for p in sorted(DIST.rglob("*.html")):
        s = p.read_text(encoding="utf-8")
        if ORCID not in s:
            continue
        nuevo = visible(p, sameas(s))
        if nuevo != s:
            malos.append(str(p.relative_to(DIST)))
            if not check:
                p.write_text(nuevo, encoding="utf-8")
    # Si el ancla visible cambió en la plantilla, el reemplazo no ocurre: avisar.
    for p in (PERFIL, CV):
        cuerpo = re.sub(r'<script[^>]*ld\+json.*?</script>', '', p.read_text(encoding="utf-8"), flags=re.S)
        if WD not in cuerpo and not check:
            malos.append(f"{p.relative_to(DIST)} (no se encontró dónde poner el enlace visible)")
        elif WD not in cuerpo and str(p.relative_to(DIST)) not in malos:
            malos.append(str(p.relative_to(DIST)))
    return malos


if __name__ == "__main__":
    check = "--check" in sys.argv
    r = procesar(check)
    for x in r:
        print(("FALTA " if check else "ok ") + x)
    print(f"{len(r)} página(s) {'sin Wikidata' if check else 'actualizadas'}")
    sys.exit(1 if (check and r) else 0)
