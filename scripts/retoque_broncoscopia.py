#!/usr/bin/env python3
"""Retoque de broncoscopia.cl sobre el diseño actual (pedido de David, 19-dic-2026).

Mantiene estructura, foto de portada, tarjetas y bandas oscuras. Solo quita detalles con
aspecto de diseño generado: rótulos en mayúsculas monoespaciadas, píldoras con punto,
última parte del título en otro color, íconos en cuadrado, sombras y radios grandes,
animaciones de pulso y etiquetas de color. No toca texto, enlaces ni JSON-LD.
Idempotente: si el bloque ya existe, lo reemplaza.

Uso: python3 scripts/retoque_broncoscopia.py [carpeta]   (por defecto dist/broncoscopia)
"""
import os, re, sys

PAGINAS = ['index.html', 'ebus.html', 'intervencional.html', 'navegacion.html']
INI, FIN = '<!-- retoque -->', '<!-- /retoque -->'

ROTULOS = ('.hero-badge,.eyebrow,.ebus-badge,.tag-sm,.ref-badge,.cta-eyebrow,.page-nav-eyebrow,.hero-eyebrow,'
           '.sec-eyebrow,.bio-eyebrow,.sidebar-label,.sidebar-soon,.equipo-label,.cryo-m-label,.ev-l,.hero-stat-l,'
           '.hero-stat-label,.abl-card-tag,.crio-use-tag,.indic-block-tag,.indic-sub-label,.complic-header,'
           '.ccontact-label,.footer-net-label,.study-pill,.hero-chip,.abl-desc-col h5,.abl-indic-col h5,'
           '.principle-box h4,.contact-card h4,.cta-contact-card h4,.cta-unified .cta-eyebrow,'
           '.cta-unified .contact-card h4,.cta-unified .ccontact-label,.ref-table th,.indic-table th,'
           '.ev-table thead th,.crio-ev-table th')

CSS = f"""
{ROTULOS}{{font-family:'Red Hat Display',system-ui,sans-serif!important;text-transform:none!important;letter-spacing:.01em!important;font-weight:600!important}}
.hero-badge,.ebus-badge,.study-pill,.sec-eyebrow,.hero-eyebrow,.eyebrow,.bio-eyebrow,.cta-eyebrow{{background:none!important;border:0!important;padding:0!important;border-radius:0!important;box-shadow:none!important;backdrop-filter:none!important}}
.hero-badge-dot,.ebus-pulse,.indic-dot,.sec-eyebrow-num,.sec-eyebrow-num-w{{display:none!important}}
.hero-chip,.tag-sm,.crio-use-tag,.indic-block-tag{{background:transparent!important;border:1px solid currentColor!important;border-radius:3px!important;opacity:.85}}
.tag-dx,.tag-tx,.crio-use-tag{{color:inherit!important}}
.abl-dot{{background:currentColor!important;opacity:.45}}
h1 em,h2 em,h3 em,h1 i,h2 i,.hero-title em,.hero-h1 em,.section-title em,.sec-title em,.sec-h2 em,.cta-title em,.bio-name em,.faq-h2 em{{color:inherit!important;font-style:normal!important}}
.svc-icon,.ebus-card-ico,.abl-ico,.adv-icon,.tech-pill-icon,.abl-card-icon,.stent-vs-icon{{display:none!important}}
[class*="card"],[class*="photo"],.photo-frame,.interv-photo-lg,.ebus-photo,.tech-pill,.adv-item,.study-card,.indic-block,.principle-box,.abl-row{{border-radius:6px!important}}
[class*="card"],[class*="photo"],.interv-photo-lg,.ebus-photo,.tech-pill,.adv-item,.study-card{{box-shadow:none!important}}
[class*="card"]:hover,.tech-pill:hover,.adv-item:hover{{transform:none!important;box-shadow:none!important}}
.btn-hero-primary:hover,.btn-cta-w:hover{{transform:none!important;box-shadow:none!important}}
*{{animation:none!important}}
.c-amber,.c-violet,.c-red,.c-cyan{{--tc:#1F6FEB!important}}
.abl-card{{border-top-width:1px!important}}
[style*="text-transform:uppercase"],[style*="text-transform: uppercase"]{{text-transform:none!important;letter-spacing:.01em!important}}
.step-num{{background:none!important;border:0!important;box-shadow:none!important;color:inherit!important;opacity:.6;font-weight:600!important}}

.interv-photo-lg{{max-width:72%!important;overflow:visible!important;border:1px solid #DADDE1!important;background:#fff!important;padding:12px 12px 10px!important;border-radius:6px!important;box-shadow:none!important}}
.interv-caption{{font-size:.8rem;color:#6B6B6B;margin:.45rem 0 0;line-height:1.4}}
@media(max-width:960px){{
.interv-photo-lg{{max-width:min(80%,420px)!important;width:100%!important;margin-left:auto!important;margin-right:auto!important}}
section picture{{display:block!important}}
section picture>img,section figure img,section div>img{{max-width:80%!important;height:auto!important;margin-left:auto!important;margin-right:auto!important;display:block!important}}
.interv-photo-lg picture>img{{max-width:100%!important}}
.photo-frame,.ebus-photo,.bio-photo,figure{{background:none!important;border:0!important}}
}}
"""

def _pref(sel):
    sel = sel.strip()
    if sel.startswith(':root') or sel.startswith('html') or sel == '*':
        return 'body:not(#r) *' if sel == '*' else sel
    return 'body:not(#r) ' + sel

def con_alcance(css):
    out = []
    for m in re.finditer(r'([^{}]+)\{([^{}]*)\}|(@media[^{]+\{)|(\})', css):
        if m.group(3): out.append(m.group(3))
        elif m.group(4): out.append('}')
        else: out.append(','.join(_pref(x) for x in m.group(1).split(',')) + '{' + m.group(2) + '}')
    return '\n'.join(out)

def aplicar(ruta):
    s = open(ruta, encoding='utf-8').read()
    bloque = f'{INI}\n<style id="retoque">{con_alcance(CSS)}</style>\n{FIN}'
    if INI in s:
        s = re.sub(re.escape(INI) + r'.*?' + re.escape(FIN), lambda m: bloque, s, flags=re.S)
    else:
        s = s.replace('</head>', bloque + '\n</head>', 1)
    open(ruta, 'w', encoding='utf-8').write(s)

if __name__ == '__main__':
    base = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'dist', 'broncoscopia')
    for p in PAGINAS:
        aplicar(os.path.join(base, p)); print('ok', p)
