#!/usr/bin/env python3
"""Bloque visible de autoría y revisión al final del contenido de cada página clínica.

Lee `lastReviewed` del JSON-LD de cada HTML de dist/ y escribe (o actualiza) un
<aside class="firma-rev"> justo antes del <footer>. Así el autor, el revisor, la
credencial FACS y la fecha de revisión del JSON-LD quedan visibles (ESTADO §1.3).

Idempotente. Correr después de regenerar cualquier página con los scripts de _design/
(opérculo, ICG, resecciones, esofagectomía, mediastino): esos generadores no lo incluyen.
`audit.py` falla si una página con lastReviewed no tiene el bloque o la fecha no coincide.

Uso: python3 scripts/firma.py [--check]
"""
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
DIST = RAIZ / "dist"

# Páginas con lastReviewed que no son contenido clínico: no llevan firma.
EXCLUIR = {"cirugiatoracica/perfil.html", "cirugiatoracica/docencia.html"}

MESES = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto",
         "septiembre", "octubre", "noviembre", "diciembre"]

INICIO, FIN = "<!-- firma-rev -->", "<!-- /firma-rev -->"
PATRON = re.compile(re.escape(INICIO) + r".*?" + re.escape(FIN) + r"\n\n", re.S)
AVISO_EXISTENTE = re.compile(r"no (reemplaza|sustituye) (la|una) consulta", re.I)


def fecha_larga(iso):
    a, m, d = iso.split("-")
    return f"{int(d)} de {MESES[int(m) - 1]} de {a}"


def bloque(iso, con_aviso):
    aviso = ('<br><span style="opacity:.8">Información educativa. '
             'No reemplaza la consulta médica.</span>') if con_aviso else ""
    return (
        f'{INICIO}\n'
        '<aside class="firma-rev" style="box-sizing:border-box;width:100%;max-width:1100px;margin:0 auto;'
        'padding:28px 24px 32px;font-size:14px;line-height:1.6;color:inherit">'
        '<p style="max-width:none;margin:0;border-top:1px solid rgba(128,128,128,.35);padding-top:18px">'
        'Escrito y revisado por <strong>Dr. David Lazo Pérez</strong>, cirujano torácico, FACS'
        f' · Revisión clínica: <time datetime="{iso}">{fecha_larga(iso)}</time>'
        ' · <a href="https://cirugiatoracica.cl/perfil" style="color:inherit">Perfil</a>'
        ' · <a href="https://cirugiatoracica.cl/cv" style="color:inherit">Currículum</a>'
        f'{aviso}</p></aside>\n{FIN}\n\n'
    )


def objetivo(ruta):
    rel = ruta.relative_to(DIST).as_posix()
    if rel in EXCLUIR or not rel.endswith(".html"):
        return None
    texto = ruta.read_text(encoding="utf-8")
    m = re.search(r'"lastReviewed"\s*:\s*"(\d{4}-\d{2}-\d{2})"', texto)
    return (texto, m.group(1)) if m else None


def procesar(check=False):
    cambios = []
    for ruta in sorted(DIST.glob("*/**/*.html")):
        res = objetivo(ruta)
        if not res:
            continue
        texto, iso = res
        sin = PATRON.sub("", texto)
        # El hub tenía una firma en el pie; queda reemplazada por el bloque.
        sin = sin.replace("<br>Revisado por Dr. David Lazo Pérez, cirujano torácico — actualizado agosto 2026", "")
        con_aviso = not AVISO_EXISTENTE.search(re.sub(r"<[^>]+>", " ", sin))
        i = sin.find("<footer")
        if i < 0:
            print(f"  ✗ sin <footer>: {ruta.relative_to(DIST)}")
            continue
        i = sin.rfind("\n", 0, i) + 1  # inicio de la línea del <footer>
        nuevo = sin[:i] + bloque(iso, con_aviso) + sin[i:]
        if nuevo != texto:
            cambios.append(ruta.relative_to(DIST).as_posix())
            if not check:
                ruta.write_text(nuevo, encoding="utf-8")
    return cambios


if __name__ == "__main__":
    check = "--check" in sys.argv
    c = procesar(check)
    for r in c:
        print(("  ✗ firma desactualizada: " if check else "  ✓ ") + r)
    print(f"{len(c)} {'desfases' if check else 'páginas actualizadas'}")
    sys.exit(1 if (check and c) else 0)
