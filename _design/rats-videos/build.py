#!/usr/bin/env python3
"""Páginas de visualización de video de rats.cl (/video y /video/<slug>).

Google solo indexa un video cuando es el contenido principal de la página
(«El vídeo no está en una página de visualización»). Cada página lleva el video
arriba, la descripción ya publicada en su página de procedimiento (texto literal,
sin afirmaciones nuevas) y un enlace a esa página.

Uso: python3 _design/rats-videos/build.py   (desde la raíz del repo)
Después: firma.py, entidad.py, youtube.py, wikidata.py, espacio.py, videolinks.py, lastmod.py y audit.py (en scripts/)
Plantilla: dist/rats/tumores-mediastino.html (cabecera, contacto, pie y nodo Physician).
Los datos de cada video (nombre, descripción, duración, fecha, miniatura) se leen
del VideoObject de su página de procedimiento: editar allá, no aquí.
"""
import json, re, html, pathlib

R = pathlib.Path('dist/rats')
TPL = (R / 'tumores-mediastino.html').read_text(encoding='utf-8')

# slug, página de origen (relativa a dist/rats), @id del VideoObject o embed, YouTube ID, formato
# Título de pestaña: «<corto> · Dr. David Lazo Pérez» (≤60; regla 20-oct: el nombre completo no se acorta)
TITULO = {
    "reseccion-primera-costilla": "Resección robótica 1.ª costilla",
    "lobectomia-superior-derecha": "Lobectomía superior derecha robótica",
    "segmentectomia-s2-icg": "Segmentectomía S2 robótica con ICG",
    "nodulo-pulmonar-icg": "Nódulo pulmonar: resección con ICG",
    "conducto-toracico-icg": "Conducto torácico: ligadura con ICG",
    "timectomia-subxifoidea": "Timectomía robótica subxifoidea",
    "timectomia-hemitorax-izquierdo": "Timectomía robótica izquierda",
    "tumor-neurogenico-mediastino": "Tumor neurogénico: resección robótica",
    "esofagectomia-mckeown": "Esofagectomía McKeown robótica",
    "esofagectomia-ivor-lewis": "Esofagectomía Ivor Lewis robótica"
}

VIDEOS = [
    ('reseccion-primera-costilla', 'operculo-toracico/tratamiento.html', 'dY3bHCgoaZs', 'Síndrome del opérculo torácico: tratamiento'),
    ('lobectomia-superior-derecha', 'resecciones/lobectomia.html', 'HB6RPEX-mCc', 'Lobectomía robótica'),
    ('segmentectomia-s2-icg', 'verde-indocianina/segmentectomia.html', 'BykskDhQulc', 'Segmentectomía con verde de indocianina'),
    ('nodulo-pulmonar-icg', 'verde-indocianina/nodulos.html', 'w076_YlJ5XE', 'Nódulos pulmonares con verde de indocianina'),
    ('conducto-toracico-icg', 'verde-indocianina/conducto-toracico.html', 'EW5Z0sYQY-E', 'Conducto torácico con verde de indocianina'),
    ('timectomia-subxifoidea', 'timectomia-miastenia.html', 'MM3SPFpmpZo', 'Timectomía en miastenia gravis'),
    ('timectomia-hemitorax-izquierdo', 'tumores-mediastino.html', 'GJTmgVj_ilA', 'Tumores de mediastino'),
    ('tumor-neurogenico-mediastino', 'tumores-mediastino.html', 'w8D6EowlRTQ', 'Tumores de mediastino'),
    ('esofagectomia-mckeown', 'esofagectomia.html', 'LtiA-GZl6j8', 'Esofagectomía robótica'),
    ('esofagectomia-ivor-lewis', 'esofagectomia.html', 'lNsIUog6s_A', 'Esofagectomía robótica'),
]

def ld_blocks(s):
    for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', s, re.S):
        try:
            yield json.loads(m.group(1))
        except Exception:
            pass

def find_video(src, ytid):
    s = (R / src).read_text(encoding='utf-8')
    found = []
    def walk(o):
        if isinstance(o, dict):
            if o.get('@type') == 'VideoObject':
                found.append(o)
            for v in o.values(): walk(v)
        elif isinstance(o, list):
            for v in o: walk(v)
    for b in ld_blocks(s): walk(b)
    # por ID de YouTube en embedUrl/thumbnail, o por el MP4 propio que aparece junto al enlace de YouTube
    for v in found:
        if ytid in json.dumps(v):
            return v, s
    i = s.find('shorts/' + ytid)
    mp4s = re.findall(r'src="/videos/([a-z0-9-]+)\.mp4"', s[:i]) if i > 0 else []
    if mp4s:
        for v in found:
            if mp4s[-1] + '.mp4' in (v.get('contentUrl') or ''):
                return v, s
    raise SystemExit(f'No encuentro el VideoObject de {ytid} en {src}')

def physician_block():
    for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', TPL, re.S):
        if '"@type": "Physician"' in m.group(1):
            return m.group(0)
    raise SystemExit('Sin nodo Physician en la plantilla')

def head_parts():
    style = re.search(r'\s*<style>.*?</style>', TPL, re.S).group(0)
    ga = TPL[TPL.index('<!-- Google Analytics'):TPL.index('<link rel="stylesheet" href="/espacio.css">')]
    topbar = TPL[TPL.index('<body>'):TPL.index('  <header')]
    tail = TPL[TPL.index('<section id="contacto"'):]
    tail = re.sub(r'\n?<!-- firma-rev -->.*?<!-- /firma-rev -->\n?', '\n', tail, flags=re.S)
    return style, ga, topbar, tail

E = html.escape
STYLE, GA, TOPBAR, TAIL = head_parts()
PHYS = physician_block()
FONTS = '''  <link rel="preconnect" href="https://fonts.googleapis.com" />
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
<link href="https://fonts.googleapis.com/css2?family=Bebas+Neue&family=Public+Sans:ital,wght@0,400;0,500;0,700;1,400&display=swap" rel="stylesheet" />
'''
EYE = "font-size:10.5px;font-weight:700;letter-spacing:0.2em;text-transform:uppercase;color:#C4500E"
NAVA = "font-family:'Public Sans',sans-serif;font-size:11px;font-weight:700;letter-spacing:0.16em;text-transform:uppercase;padding:14px 18px;display:block;text-decoration:none;border-right:1px solid #333;color:#9A9A9A"

def head(title, desc, url, image, ld):
    return f'''<!DOCTYPE html>
<html lang="es-CL">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{E(title)}</title>
  <meta name="description" content="{E(desc)}" />
  <meta property="og:type" content="video.other" />
  <meta property="og:site_name" content="Cirugía Robótica RATS · Dr. David Lazo Pérez" />
  <meta property="og:title" content="{E(title)}" />
  <meta property="og:description" content="{E(desc)}" />
  <meta property="og:url" content="{url}" />
  <meta property="og:image" content="{image}" />
  <meta property="og:locale" content="es_CL" />
  <meta name="robots" content="index, follow, max-snippet:-1, max-image-preview:large, max-video-preview:-1" />
  <meta name="author" content="Dr. David Lazo Pérez" />
  <link rel="canonical" href="{url}" />
{FONTS}{STYLE}
  {PHYS}
{ld}
{GA}<link rel="stylesheet" href="/espacio.css">
</head>
'''

def header(eyebrow, h1, lead, back_href, back_label):
    return f'''{TOPBAR}  <header style="border-bottom:3px solid #0B0B0B">
      <div style="max-width:1280px;margin:0 auto;padding:20px 24px 0;display:flex;flex-wrap:wrap;align-items:flex-end;justify-content:space-between;gap:16px">
        <div>
          <p style="{EYE};margin-bottom:6px">{eyebrow}</p>
          <h1 style="font-family:'Bebas Neue',sans-serif;font-size:clamp(40px,6.5vw,96px);line-height:0.88;letter-spacing:0.005em">{E(h1)}</h1>
        </div>
        <a href="#contacto" style="background:#C4500E;color:#fff;font-size:11px;font-weight:700;letter-spacing:0.16em;text-transform:uppercase;padding:14px 18px;margin-bottom:8px" class="hv5">Agendar consulta</a>
      </div>
      <div style="max-width:1280px;margin:0 auto;padding:14px 24px 0">
        <p style="font-size:13px;border-top:1px solid #0B0B0B;padding-top:10px;padding-bottom:14px">{lead}</p>
      </div>
    </header>
    <nav aria-label="Videos" style="position:sticky;top:0;z-index:50;background:#0B0B0B;color:#F6F5F1">
      <div style="max-width:1280px;margin:0 auto;padding:0 24px;display:flex;flex-wrap:wrap;align-items:stretch">
        <a href="https://rats.cl" style="{NAVA}" class="hv4">← rats.cl</a>
        <a href="{back_href}" style="{NAVA};color:#F6F5F1" class="hv4">{back_label}</a>
      </div>
    </nav>
'''

def iso_dur(d):
    m = re.fullmatch(r'PT(?:(\d+)M)?(?:(\d+)S)?', d or '')
    if not m: return ''
    mi, se = int(m.group(1) or 0), int(m.group(2) or 0)
    return f'{mi}:{se:02d}'

def fecha(iso):
    meses = 'enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre'.split()
    y, mo, d = iso[:10].split('-')
    return f'{int(d)} de {meses[int(mo)-1]} de {y}'

items = []
for slug, src, ytid, src_label in VIDEOS:
    v, s = find_video(src, ytid)
    name = v['name'].replace(' | RATS', '').strip()
    desc = v['description'].strip()
    rev = re.search(r'"lastReviewed"\s*:\s*"(\d{4}-\d{2}-\d{2})"', s).group(1)
    src_url = 'https://rats.cl/' + src.replace('index.html', '').replace('.html', '').rstrip('/')
    url = f'https://rats.cl/video/{slug}'
    yt = f'https://www.youtube.com/shorts/{ytid}'
    thumb = v.get('thumbnailUrl')
    local = (v.get('contentUrl') or '').startswith('https://rats.cl/videos/')
    if local:
        player = (f'<video controls playsinline preload="metadata" poster="{thumb.replace("https://rats.cl", "")}" '
                  f'aria-label="{E(name)} — Dr. David Lazo Pérez" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;display:block">'
                  f'<source src="{v["contentUrl"].replace("https://rats.cl", "")}" type="video/mp4"></video>')
    else:
        player = (f'<iframe src="https://www.youtube-nocookie.com/embed/{ytid}?rel=0" title="{E(name)} — Dr. David Lazo Pérez" '
                  f'allow="accelerometer; encrypted-media; gyroscope; picture-in-picture; fullscreen" allowfullscreen loading="eager" '
                  f'style="position:absolute;inset:0;width:100%;height:100%;border:0"></iframe>')
    vo = {
        "@context": "https://schema.org",
        "@type": "VideoObject",
        "@id": url + '#video',
        "name": name,
        "description": desc,
        "uploadDate": v['uploadDate'],
        "thumbnailUrl": thumb,
        "inLanguage": "es-CL",
        "author": {"@id": "https://cirugiatoracica.cl/#david-lazo"},
        "mainEntityOfPage": {"@id": url + '#webpage'},
    }
    if v.get('duration'): vo['duration'] = v['duration']
    if local: vo['contentUrl'] = v['contentUrl']
    else: vo['embedUrl'] = f'https://www.youtube-nocookie.com/embed/{ytid}'
    page = {
        "@context": "https://schema.org",
        "@type": "MedicalWebPage",
        "@id": url + '#webpage',
        "url": url,
        "name": name,
        "description": desc,
        "inLanguage": "es-CL",
        "mainEntity": {"@id": url + '#video'},
        "isPartOf": {"@id": "https://rats.cl/video#webpage"},
        "author": {"@id": "https://cirugiatoracica.cl/#david-lazo"},
        "reviewedBy": {"@id": "https://cirugiatoracica.cl/#david-lazo"},
        "lastReviewed": rev,
    }
    ld = ''.join(f'  <script type="application/ld+json">\n{json.dumps(o, ensure_ascii=False, indent=2)}\n  </script>\n' for o in (page, vo))
    meta_desc = desc if len(desc) <= 158 else desc[:desc.rfind(' ', 0, 150)].rstrip(',;:') + '…'
    title = f'{TITULO[slug]} · Dr. David Lazo Pérez'
    assert len(title) <= 60, title
    dur = iso_dur(v.get('duration'))
    datos = ' · '.join(x for x in [f'Duración {dur}' if dur else '', f'Publicado el {fecha(v["uploadDate"])}', 'Sin audio' if local else ''] if x)
    body = header(f'<a href="https://rats.cl" style="color:#C4500E">RATS</a> · <a href="/video" style="color:#C4500E">Videos</a> · Dr. David Lazo Pérez',
                  name, 'Video quirúrgico del Dr. David Lazo Pérez, cirujano torácico.', src_url, src_label + ' →')
    body += f'''    <main style="max-width:1280px;margin:0 auto;padding:0 24px">
    <section style="padding:32px 0;border-bottom:1px solid #0B0B0B">
      <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:40px;align-items:start">
        <div style="max-width:420px;width:100%">
          <div style="position:relative;aspect-ratio:9/16;border:2px solid #0B0B0B;background:#0B0B0B">{player}</div>
          <p style="font-size:14px;margin-top:8px"><a href="{yt}" target="_blank" rel="noopener">Ver en YouTube →</a></p>
        </div>
        <div>
          <p style="{EYE};margin-bottom:12px">Qué muestra el video</p>
          <p style="font-size:17px;line-height:1.7;max-width:62ch">{E(desc)}</p>
          <p style="font-size:13px;color:#3A3A3A;margin-top:16px">{datos}</p>
          <p style="font-size:15px;margin-top:24px"><a href="{src_url}">Página completa: {E(src_label)} →</a></p>
          <p style="font-size:15px;margin-top:8px"><a href="/video">Todos los videos →</a></p>
        </div>
      </div>
    </section>
  </main>
'''
    out = R / 'video' / f'{slug}.html'
    out.parent.mkdir(exist_ok=True)
    out.write_text(head(title, meta_desc, url, thumb, ld) + body + TAIL, encoding='utf-8')
    items.append((slug, name, thumb, dur, src_label))
    print('✓', out, len(title), len(meta_desc))

# Índice /video
url = 'https://rats.cl/video'
desc_idx = 'Videos quirúrgicos de cirugía torácica robótica del Dr. David Lazo Pérez: opérculo torácico, resecciones pulmonares, mediastino y esófago.'
lst = {
    "@context": "https://schema.org",
    "@type": "CollectionPage",
    "@id": url + '#webpage',
    "url": url,
    "name": "Videos de cirugía torácica robótica",
    "description": desc_idx,
    "inLanguage": "es-CL",
    "author": {"@id": "https://cirugiatoracica.cl/#david-lazo"},
    "hasPart": [{"@id": f'https://rats.cl/video/{s}#webpage'} for s, *_ in items],
}
ld = f'  <script type="application/ld+json">\n{json.dumps(lst, ensure_ascii=False, indent=2)}\n  </script>\n'
cards = '\n'.join(
    f'''        <a href="/video/{s}" style="display:block;color:#0B0B0B;border:2px solid #0B0B0B;background:#fff" class="hv3c">
          <img src="{t.replace("https://rats.cl", "")}" alt="{E(n)}" width="360" height="640" loading="lazy" style="display:block;width:100%;aspect-ratio:9/16;object-fit:cover" />
          <span style="display:block;padding:12px 14px"><span style="display:block;font-weight:700;font-size:15px;line-height:1.35">{E(n)}</span><span style="display:block;font-size:12px;color:#3A3A3A;margin-top:6px">{E(lbl)}{" · " + d if d else ""}</span></span>
        </a>''' for s, n, t, d, lbl in items)
body = header('<a href="https://rats.cl" style="color:#C4500E">RATS</a> · Videos · Dr. David Lazo Pérez',
              'Videos de cirugía robótica', 'Videos quirúrgicos del Dr. David Lazo Pérez, cirujano torácico. Cada uno enlaza a la página de su procedimiento.',
              'https://www.youtube.com/@david-lazo-torax', 'Canal de YouTube →')
body += f'''    <main style="max-width:1280px;margin:0 auto;padding:0 24px">
    <section style="padding:32px 0">
      <div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:24px">
{cards}
      </div>
    </section>
  </main>
'''
img0 = items[0][2]
(R / 'video' / 'index.html').write_text(head('Videos de cirugía robótica · Dr. David Lazo Pérez', desc_idx, url, img0, ld) + body + TAIL, encoding='utf-8')
print('✓ índice')
