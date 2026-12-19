#!/usr/bin/env python3
"""Capa de estilo «D a color» para broncoscopia.cl (aprobada por David el 19-dic-2026).

Solo cambia el diseño: inyecta una hoja de estilo que se impone a la existente. No toca
texto, títulos, enlaces ni JSON-LD. Es idempotente: si el bloque ya existe, lo reemplaza.

Uso: python3 scripts/estilo_d.py [carpeta]   (por defecto dist/broncoscopia)
_design/broncoscopia-navegacion/build.py lo llama al final.
"""
import os, re, sys

PAGINAS = ['index.html', 'ebus.html', 'intervencional.html', 'navegacion.html']
INI, FIN = '<!-- estilo-d -->', '<!-- /estilo-d -->'
FUENTE = '<link href="https://fonts.googleapis.com/css2?family=Instrument+Sans:wght@400;500;600&display=swap" rel="stylesheet">'

CSS = r"""
:root{--d-ink:#111;--d-txt:#3B3B3B;--d-mute:#6B6B6B;--d-line:#E2E2E2;--d-acc:#1F6FEB;
--navy:#111;--navy2:#111;--teal:#1F6FEB;--teal-dark:#1F6FEB;--teal-deep:#111;--teal-lt:#1F6FEB;--teal-pale:transparent;--teal-mid:#E2E2E2;
--slate:#3B3B3B;--muted:#6B6B6B;--text:#111;--border:#E2E2E2;--border2:#E2E2E2;--bg2:#fff;--bg3:#fff;--bg-alt:#fff;--bg-dark:#fff;
--serif:'Instrument Sans',system-ui,sans-serif;--sans:'Instrument Sans',system-ui,sans-serif}
body,body *:not(svg):not(path):not(circle):not(line):not(rect):not(polyline):not(polygon){font-family:'Instrument Sans',system-ui,-apple-system,sans-serif!important}
body{background:#fff!important;color:var(--d-ink)!important;-webkit-font-smoothing:antialiased}
body *{border-radius:0!important;box-shadow:none!important;text-shadow:none!important;backdrop-filter:none!important}
body *::before,body *::after{box-shadow:none!important}
h1,h2,h3,h4{color:var(--d-ink)!important;font-weight:500!important;letter-spacing:-.02em!important}
h1 em,h2 em,h3 em,h1 i,h2 i,h1 span,h2 span{color:inherit!important;-webkit-text-fill-color:currentColor!important;background:none!important;font-style:normal!important}
strong,b{color:inherit!important}
p,li,td,dd{color:var(--d-txt)}
a{color:inherit}
/* etiquetas mayúsculas y monoespaciadas: pasan a línea gris en sentence case */
.eyebrow,.sec-eyebrow,.hero-eyebrow,.cta-eyebrow,.bio-eyebrow,.ebus-badge,.ebus-photo-tag,.cryo-m-label,.study-pill,.indic-block-tag,.crio-use-tag,.abl-card-tag,.sidebar-label,
.ccontact-label,.contact-card h4,.footer-net-label,.ref-badge,.tag-sm,.hero-chip,.tech-pill,.ref-table th,.indic-table th,.ev-table th,.crio-ev-table th,table th,.stent-tl-year,.abl-kpi-l,.ev-l,.hero-stat-l,.hero-stat-label,.bio-cred-l,.complic-header,header.trans,header.aguda,header.tardia{
text-transform:none!important;letter-spacing:0!important;font-weight:500!important;color:var(--d-mute)!important;background:none!important;border:0!important;padding-left:0!important;padding-right:0!important}
.eyebrow,.sec-eyebrow,.hero-eyebrow,.cta-eyebrow,.bio-eyebrow,.ebus-badge{font-size:14px!important;display:block!important;margin-bottom:10px!important}
.sec-eyebrow-num,.ebus-pulse,.sidebar-dot,.indic-dot,.abl-dot{display:none!important}
/* íconos decorativos */
.svc-icon,.ebus-card-ico,.abl-ico,.adv-icon,.ccontact-ico,.sn-mark,.nav-logo-mark,.tech-pill-icon,.abl-card-icon,.stent-vs-icon,.btn-hero-primary svg,.perfil-box svg,.topbar-back svg,.contact-card h4 svg{display:none!important}
/* barra de red y menú */
.topbar{background:#fff!important;border:0!important;color:var(--d-mute)!important;font-size:12.5px!important;justify-content:flex-end!important}
.topbar a,.topbar span{color:var(--d-mute)!important;text-transform:none!important;letter-spacing:0!important;font-weight:400!important;font-size:12.5px!important}
#main-nav,#site-nav{background:#fff!important;border-bottom:1px solid var(--d-line)!important}
.nav-logo-text,#site-nav .sn-text{font-weight:600!important;font-size:17px!important;color:var(--d-ink)!important;letter-spacing:0!important}
.nav-links a,#site-nav .sn-links a{color:var(--d-mute)!important;font-weight:400!important;font-size:15px!important}
.nav-links a:hover,#site-nav .sn-links a:hover,#site-nav .sn-links a[aria-current=page]{color:var(--d-ink)!important}
.nav-cta,#site-nav .sn-cta{background:none!important;color:var(--d-ink)!important;border-bottom:1.5px solid var(--d-acc)!important;padding:0 0 2px!important;font-weight:500!important;font-size:15px!important}
@media(max-width:900px){#site-nav .sn-links,.nav-links{background:#fff!important;border-bottom:1px solid var(--d-line)!important}
#site-nav .sn-links a,.nav-links a{color:var(--d-ink)!important;border-bottom:1px solid var(--d-line)!important}}
/* botones: texto con subrayado azul */
.btn-hero-primary,.btn-hero-secondary,.svc-link,.pubs-all,a[href="/#contacto"][style],a[href="#contacto"][style]{background:none!important;color:var(--d-ink)!important;border:0!important;border-bottom:1.5px solid var(--d-acc)!important;padding:0 0 2px!important;font-weight:500!important;font-size:16px!important;display:inline-block!important}
.btn-hero-primary:hover,.btn-hero-secondary:hover,.svc-link:hover,.pubs-all:hover{color:var(--d-acc)!important}
a:focus-visible{outline:2px solid var(--d-acc)!important;outline-offset:3px}
/* portada: foto a todo el ancho y texto debajo */
.hero{background:#fff!important;min-height:0!important;padding:0!important;display:block!important;overflow:visible!important}
.hero-overlay{display:none!important}
#hero-bg{position:relative!important;inset:auto!important;height:78vh!important;min-height:460px!important;transform:none!important;
background-image:url('imgs/navegacion-pabellon.jpg')!important;background-image:image-set(url('imgs/navegacion-pabellon.webp') type('image/webp'),url('imgs/navegacion-pabellon.jpg') type('image/jpeg'))!important;
background-position:50% 16%!important;background-size:cover!important}
.hero-content{display:grid!important;grid-template-columns:7fr 5fr;gap:24px 56px;max-width:1200px!important;margin:0 auto!important;padding:40px 24px 48px!important;align-items:start}
.hero-content .hero-h1{grid-row:1/3}
.hero-h1{color:var(--d-ink)!important;font-size:clamp(34px,4.4vw,58px)!important;line-height:1.08!important;margin:0!important}
.hero-lead{color:var(--d-txt)!important;font-size:19px!important;margin:0!important;max-width:none!important}
.hero-actions{display:flex!important;gap:28px!important;margin:0!important}
.hero-statsbar{background:none!important;border:0!important;max-width:1200px;margin:0 auto 80px!important;padding:0 24px!important;display:flex!important;gap:0!important}
.hero-stat{border:0!important;border-top:1px solid var(--d-line)!important;padding:16px 24px 0 0!important;text-align:left!important;flex:1}
.hero-stat-num{color:var(--d-ink)!important;font-size:28px!important;font-weight:500!important}
.hero-stat-label{font-size:14px!important}
.hero-statsbar{align-items:flex-start!important}
/* encabezados de subpáginas */
.hero-bg{background:none!important}
.hero-inner{max-width:1200px!important;margin:0 auto!important;padding:72px 24px 64px!important;border-bottom:1px solid var(--d-line)}
.hero-title,.hero .hero-h1{color:var(--d-ink)!important;font-size:clamp(34px,4.4vw,58px)!important;line-height:1.08!important}
.hero-sub{color:var(--d-txt)!important;font-size:19px!important;max-width:40em}
.hero-sub strong{color:var(--d-ink)!important}
.hero-chips{gap:6px 18px!important}
.hero-chip{font-size:14px!important}
.hero-stats{background:none!important;border:0!important;padding:0!important}
.hero-stat-row{border-top:1px solid var(--d-line)!important;padding:14px 0!important}
.hero-stat-n{color:var(--d-ink)!important;font-weight:500!important}
.hero-stat-sep{display:none!important}
/* secciones: todo blanco, separadas por espacio */
.section,.section-alt,.section-dark,.sec,.sec-alt,.content-section,.evidence-strip,.cryo-intro,.cryo,.cta-section{background:#fff!important;color:var(--d-ink)!important}
.section-dark *,.cryo-intro *{color:inherit}
.section-dark p,.section-dark li,.section-lead-w,.cryo-intro p{color:var(--d-txt)!important}
.section-title,.section-title-w,.sec-title,.sec-h2,.faq-h2,.cta-title,.bio-name{color:var(--d-ink)!important;font-weight:500!important;letter-spacing:-.02em!important}
.section-lead,.sec-lead,.pubs-intro{color:var(--d-mute)!important}
/* tarjetas → filas con línea fina */
.svc-card,.ebus-card,.indic-card,.abl-row,.adv-item,.study-card,.contact-card,.ccontact-link,.perfil-box,.equipo-box,.img-list-block,.complic-card,.stent-vs-card,.abl-card,.crio-use,.indic-block,.cryo-m-card,.principle-box,.crio-advantage,.ev-stat,.ev-kpi,.bio-cred,.step,.tech-pill,.study-kpi,.abl-kpi,.photo-frame,.ebus-photo,.interv-visual,.stent-tl-item,.medicos-grid>*,.crio-evidence{
background:none!important;border:0!important;border-top:1px solid var(--d-line)!important;padding-left:0!important;padding-right:0!important;color:var(--d-ink)!important;transform:none!important}
.photo-frame,.ebus-photo,.interv-visual{border-top:0!important;padding:0!important}
.photo-frame img,.ebus-photo img,.interv-visual img,.bio-photo img,.doctor-photo img{border-radius:0!important}
.principle-box *,.cryo-m-card *,.crio-advantage *{color:inherit!important}
.principle-box p,.cryo-m-card p,.crio-advantage li{color:var(--d-txt)!important}
.services-row,.ebus-cards,.indic-grid,.study-grid,.complic-grid,.stent-vs-grid,.crio-uses-grid,.tech-grid{gap:0 32px!important}
.step-num{background:none!important;color:var(--d-mute)!important;border:0!important;width:auto!important;font-weight:500!important}
.tag-dx,.tag-tx,.tag-maligna,.tag-benigna{color:var(--d-mute)!important;background:none!important}
.stent-pro,.stent-con,.ev-win{color:var(--d-ink)!important;background:none!important}
.ev-val-cryo,.ev-val-tbna{color:var(--d-ink)!important}
.bio-cred-n,.ev-n,.abl-kpi-n,.study-kpi{color:var(--d-ink)!important;font-weight:500!important}
.c-amber,.c-red,.c-violet{border-color:var(--d-line)!important;color:inherit!important}
header.maligna,header.benigna,header.trans,header.aguda,header.tardia{background:none!important}
.abl-card-header,.stent-vs-header,.crio-evidence-header{background:none!important;border-top:0!important}
/* tablas */
table{border-collapse:collapse!important;background:none!important}
table th{border-bottom:1px solid var(--d-ink)!important;background:none!important;font-size:14px!important}
table td{border-bottom:1px solid var(--d-line)!important;background:none!important}
table tr{background:none!important}
table td span[style],table td span[class]{background:none!important;color:inherit!important;padding:0!important}
/* preguntas frecuentes */
.faq-item{border:0!important;border-top:1px solid var(--d-line)!important;background:none!important}
.faq-arrow{background:none!important;border:0!important;color:var(--d-mute)!important}
/* publicaciones */
.pubs-item{border:0!important;border-top:1px solid var(--d-line)!important;padding-left:0!important;background:none!important}
.pubs-meta a,.content a:not([class]),.section a:not([class]),.sec a:not([class]){color:var(--d-acc)!important}
/* bio */
.bio-photo,.doctor-photo{background:none!important;border:0!important}
.bio-role{color:var(--d-mute)!important}
/* contacto: sin degradado ni vidrio */
.cta-unified{background:#fff!important;border-top:1px solid var(--d-ink)!important;text-align:left!important;padding:56px 24px 80px!important}
.cta-unified::before{display:none!important}
.cta-unified>*{max-width:1200px;margin-left:auto!important;margin-right:auto!important}
.cta-unified .cta-title{color:var(--d-ink)!important;font-size:clamp(28px,3.2vw,42px)!important;font-weight:500!important}
.cta-unified .cta-contact-grid{grid-template-columns:repeat(3,minmax(0,1fr))!important;max-width:1200px!important;gap:0 48px!important}
.cta-unified .contact-card{border-top:0!important;padding:0!important}
.cta-unified .ccontact-links{gap:0!important}
.cta-unified .ccontact-link{padding:14px 0!important;border-top:1px solid var(--d-line)!important;background:none!important}
.cta-unified .ccontact-val{color:var(--d-ink)!important;font-size:16px!important;font-weight:500!important}
.cta-unified .ccontact-label{font-size:13px!important}
.cta-unified .cta-contact-grid>div:first-child p,.cta-unified .cta-contact-grid>div:first-child{color:var(--d-ink)!important}
.cta-unified img{width:96px!important;height:96px!important;object-fit:cover!important}

/* estilos en línea heredados: fondos de color, bordes y texto blanco */
main [style*="background"]:not(img):not(video),.cta-section [style*="background"]{background:none!important}
main [style*="border:1px solid"],main [style*="border: 1px solid"]{border-color:var(--d-line)!important}
main [style*="border-left"]{border-left-color:var(--d-line)!important}
main p[style*="color"],main span[style*="color"],main div[style*="color"],main strong[style*="color"],.cta-section p[style*="color"]{color:var(--d-txt)!important}
main p[style*="font-weight:700"][style*="color"],main p[style*="font-weight:800"][style*="color"]{color:var(--d-ink)!important}
main p[style*="text-transform:uppercase"],main div[style*="text-transform:uppercase"],main span[style*="text-transform:uppercase"]{text-transform:none!important;letter-spacing:0!important;color:var(--d-mute)!important}
.cryo-intro::before,.cryo-intro::after,.cta-section::before,.cta-section::after{display:none!important}
.indic-block,.indic-block-header,.indic-block-header.maligna,.indic-block-header.benigna{background:none!important;border:0!important}
.indic-block{border-top:1px solid var(--d-line)!important}
/* contacto de subpáginas (.cta-section) igual que la portada */
.cta-section{background:#fff!important;border-top:1px solid var(--d-ink)!important;text-align:left!important;padding:56px 24px 80px!important}
.cta-section>*{max-width:1200px;margin-left:auto!important;margin-right:auto!important}
.cta-section .cta-title{color:var(--d-ink)!important;font-size:clamp(28px,3.2vw,42px)!important;font-weight:500!important}
.cta-section .cta-contact-grid{grid-template-columns:repeat(3,minmax(0,1fr))!important;max-width:1200px!important;gap:0 48px!important}
.cta-section .contact-card{border-top:0!important;padding:0!important}
.cta-section .ccontact-links{gap:0!important;display:flex!important;flex-direction:column!important}
.cta-section .ccontact-link{padding:14px 0!important;border-top:1px solid var(--d-line)!important;background:none!important;display:flex!important;gap:12px}
.cta-section .ccontact-val,.cta-unified .ccontact-val{display:block!important;color:var(--d-ink)!important;font-size:16px!important;font-weight:500!important}
.cta-section .ccontact-label{font-size:13px!important;display:block!important}
.cta-section .cta-contact-grid p,.cta-unified .cta-contact-grid p{color:var(--d-ink)!important}
.cta-section img,.cta-unified img{width:96px!important;height:96px!important;object-fit:cover!important;border:0!important}
/* ajustes finos */
.hero-eyebrow::before,.hero-eyebrow::after,.sec-eyebrow::before,.eyebrow::before{display:none!important}
.btn-hero-primary,.btn-hero-secondary{width:auto!important;justify-content:flex-start!important}
.hero-actions{flex-direction:row!important;flex-wrap:wrap!important;align-items:center!important}
.hero-stat-row{text-align:left!important}
.hero-stats{width:100%!important}
/* firma y pie */
.firma-rev,.firma-rev p{color:var(--d-mute)!important;font-size:14px!important}
footer{background:#111!important;color:#A8A8A8!important}
footer *{color:#A8A8A8!important;text-transform:none!important;letter-spacing:0!important}
footer a{color:#D8D8D8!important}
/* barra lateral de subpáginas */
.sidebar{background:#fff!important}
.sidebar-item,.sidebar-sub{color:var(--d-mute)!important}
.sidebar-item.active{color:var(--d-ink)!important;font-weight:600!important}
@media(max-width:900px){
.hero-content{grid-template-columns:1fr!important;gap:20px!important;padding:28px 18px 32px!important}
.hero-content .hero-h1{grid-row:auto}
#hero-bg{height:56vh!important;min-height:320px!important}
.hero-statsbar{display:grid!important;grid-template-columns:1fr 1fr!important;gap:0 20px!important;padding:0 18px!important;margin-bottom:56px!important}
.hero-stat{border-bottom:0!important;border-left:0!important;border-right:0!important;padding:14px 0 18px!important;width:auto!important}
.hero-inner{padding:40px 18px 40px!important}
.cta-unified .cta-contact-grid,.cta-section .cta-contact-grid{grid-template-columns:1fr!important}
.cta-unified,.cta-section{padding:48px 18px 64px!important}}
/* ilustración intervencional: tamaño de la página original, sin ensancharse en una columna */
.interv-photo-lg{max-width:518px!important}
@media(prefers-reduced-motion:reduce){#hero-bg{transition:none!important}}
"""

def _pref(sel):
    sel = sel.strip()
    if sel.startswith(':root') or sel.startswith('html'):
        return sel
    if sel.startswith('body'):
        return 'body:not(#d)' + sel[4:]
    return 'body:not(#d) ' + sel

def con_alcance(css):
    """Antepone body:not(#d) a cada selector: la capa gana a cualquier regla del sitio."""
    out, i = [], 0
    for m in re.finditer(r'([^{}]+)\{([^{}]*)\}|(@media[^{]+\{)|(\})', css):
        if m.group(3):
            out.append(m.group(3))
        elif m.group(4):
            out.append('}')
        else:
            sels = ','.join(_pref(x) for x in m.group(1).split(','))
            out.append(sels + '{' + m.group(2) + '}')
    return '\n'.join(out)

def aplicar(ruta):
    s = open(ruta, encoding='utf-8').read()
    bloque = f'{INI}\n{FUENTE}\n<style id="estilo-d">{con_alcance(CSS)}</style>\n{FIN}'
    if INI in s:
        s = re.sub(re.escape(INI) + r'.*?' + re.escape(FIN), lambda m: bloque, s, flags=re.S)
    else:
        s = s.replace('</head>', bloque + '\n</head>', 1)
    open(ruta, 'w', encoding='utf-8').write(s)

if __name__ == '__main__':
    base = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'dist', 'broncoscopia')
    for p in PAGINAS:
        aplicar(os.path.join(base, p))
        print('ok', p)
