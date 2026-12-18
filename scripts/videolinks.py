#!/usr/bin/env python3
"""Enlaza cada video de rats.cl con su página de visualización (/video/<slug>).

Junto a cada «Ver en YouTube» de un Short con página propia añade
« · Página del video →», y pone «Videos» en el menú de secciones de la portada.
Idempotente. Correrlo tras regenerar páginas desde _design/; audit.py lo verifica.
Uso: python3 scripts/videolinks.py [--check]
"""
import re, sys, pathlib

R = pathlib.Path(__file__).resolve().parent.parent / 'dist' / 'rats'
SLUG = {
    'dY3bHCgoaZs': 'reseccion-primera-costilla', 'HB6RPEX-mCc': 'lobectomia-superior-derecha',
    'BykskDhQulc': 'segmentectomia-s2-icg', 'w076_YlJ5XE': 'nodulo-pulmonar-icg',
    'EW5Z0sYQY-E': 'conducto-toracico-icg', 'MM3SPFpmpZo': 'timectomia-subxifoidea',
    'GJTmgVj_ilA': 'timectomia-hemitorax-izquierdo', 'w8D6EowlRTQ': 'tumor-neurogenico-mediastino',
    'LtiA-GZl6j8': 'esofagectomia-mckeown', 'lNsIUog6s_A': 'esofagectomia-ivor-lewis',
}
MENU_OLD = '      <a href="/verde-indocianina">ICG</a>\n'
MENU_NEW = MENU_OLD + '      <a href="/video">Videos</a>\n'

def procesar(check=False):
    malos = []
    for f in sorted(R.rglob('*.html')):
        rel = f.relative_to(R).as_posix()
        if rel.startswith('video/'):
            continue
        s = f.read_text(encoding='utf-8'); n = s
        for m in reversed(list(re.finditer(r'<a href="https://www\.youtube\.com/shorts/([A-Za-z0-9_-]+)"[^>]*>Ver en YouTube[^<]*</a>', s))):
            slug = SLUG.get(m.group(1))
            if not slug: continue
            href = f'/video/{slug}'
            if href in n[m.end():m.end() + 200]: continue
            style = re.search(r'style="[^"]*"', m.group(0))
            extra = f' · <a href="{href}"{" " + style.group(0) if style else ""}>Página del video →</a>'
            n = n[:m.end()] + extra + n[m.end():]
        if rel == 'index.html' and '<a href="/video">' not in n and MENU_OLD in n:
            n = n.replace(MENU_OLD, MENU_NEW, 1)
        if n != s:
            malos.append(rel)
            if not check: f.write_text(n, encoding='utf-8')
    return malos

if __name__ == '__main__':
    chk = '--check' in sys.argv
    r = procesar(chk)
    for x in r: print(('  ✗ falta enlace a /video: ' if chk else '  ✓ ') + x)
    sys.exit(1 if chk and r else 0)
