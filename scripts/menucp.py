#!/usr/bin/env python3
"""cancerpulmonar.cl: desplegable «Tratamiento» en el menú del header.

Submenú: Tratamiento según estadio (/tratamiento) y ¿Me pueden operar? (/me-pueden-operar).
Idempotente. `--check` lista las páginas sin el desplegable (lo usa audit.py).
"""
import pathlib, re, sys

RAIZ = pathlib.Path(__file__).resolve().parent.parent / 'dist' / 'cancerpulmonar'
SUB = [('/tratamiento', 'Tratamiento según estadio'), ('/me-pueden-operar', '¿Me pueden operar?')]
CSS = """
/* desplegable del menú (scripts/menucp.py) */
.nav-links .has-sub{position:relative;display:flex;align-items:center;gap:2px}
.sub-toggle{background:none;border:0;cursor:pointer;color:var(--ink);font-size:12px;padding:6px 2px;line-height:1}
.nav-links .sub{list-style:none;display:none;position:absolute;top:100%;left:-14px;min-width:240px;background:#fff;border-radius:16px;box-shadow:0 12px 30px rgba(26,25,80,.16);padding:8px;z-index:60}
.nav-links .sub a{display:block;padding:9px 12px;border-bottom:0;border-radius:10px;white-space:nowrap}
.nav-links .sub a:hover,.nav-links .sub a.active{background:var(--soft)}
.nav-links .has-sub:hover .sub,.nav-links .has-sub:focus-within .sub,.nav-links .has-sub.open .sub{display:block}
@media (max-width:1000px){
  .nav-links .has-sub{display:block}
  .sub-toggle{display:none}
  .nav-links .sub{display:block;position:static;box-shadow:none;padding:2px 0 4px 14px;min-width:0;background:none}
  .nav-links .sub a{padding:4px 0;font-size:14px}
}
"""
MARCA = '/* desplegable del menú (scripts/menucp.py) */'

def li(pagina):
    act_top = ' class="active"' if pagina in ('tratamiento.html', 'me-pueden-operar.html') else ''
    items = ''.join(
        f'<li><a href="{h}"{" class=\"active\"" if pagina == h[1:] + ".html" else ""}>{t}</a></li>'
        for h, t in SUB)
    return (f'<li class="has-sub"><a href="/tratamiento"{act_top}>Tratamiento</a>'
            f'<button class="sub-toggle" type="button" aria-label="Ver opciones de Tratamiento" aria-expanded="false" '
            f'onclick="var l=this.parentNode;l.classList.toggle(\'open\');this.setAttribute(\'aria-expanded\',l.classList.contains(\'open\'))">▾</button>'
            f'<ul class="sub">{items}</ul></li>')

PAT = re.compile(r'<li class="has-sub"><a href="/tratamiento".*?</ul></li>|<li><a href="/tratamiento"(?: class="active")?>Tratamiento</a></li>', re.S)

def procesar(check=False):
    malas = []
    for f in sorted(RAIZ.glob('*.html')):
        s = f.read_text(encoding='utf-8')
        m = PAT.search(s[:s.find('</header>')] if '</header>' in s else s)
        if not m:
            continue
        nuevo = li(f.name)
        if m.group(0) != nuevo:
            if check:
                malas.append(str(f.relative_to(RAIZ.parent.parent)))
            else:
                s = s[:m.start()] + nuevo + s[m.end():]
                f.write_text(s, encoding='utf-8')
    css = RAIZ / 'estilo.css'
    c = css.read_text(encoding='utf-8')
    if MARCA not in c:
        if check:
            malas.append('dist/cancerpulmonar/estilo.css')
        else:
            css.write_text(c.rstrip('\n') + '\n' + CSS, encoding='utf-8')
    return malas

if __name__ == '__main__':
    r = procesar(check='--check' in sys.argv)
    print('\n'.join(r) if r else 'OK')
