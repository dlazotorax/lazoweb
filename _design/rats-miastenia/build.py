# Genera rats.cl/timectomia-miastenia a partir de la plantilla de /resecciones/lobectomia
# Uso: python3 _design/rats-miastenia/build.py dist/rats/resecciones/lobectomia.html dist/rats/timectomia-miastenia.html [VID_BASE]
# Después: python3 scripts/entidad.py && python3 scripts/firma.py && python3 scripts/lastmod.py
import sys, re, json, os, html as _html
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "figura.py"), encoding="utf-8").read())
src = open(sys.argv[1], encoding='utf-8').read()
URL = "https://rats.cl/timectomia-miastenia"
TITLE = "Timectomía robótica en miastenia · Dr. David Lazo Pérez"
DESC = ("Timectomía robótica subxifoidea en miastenia gravis generalizada: a quién se indica, "
        "preparación con el neurólogo, técnica, postoperatorio y preguntas.")
FECHA = "2026-12-06"

# Verificadas en PubMed el 6-dic-2026 (texto completo del consenso 2016 y 2020; resumen de la extensión de MGTX; texto completo de Kaminski 2024, PMC11178544)
REFS = [
 ("Sanders DB, Wolfe GI, Benatar M, et al. International consensus guidance for management of myasthenia gravis: executive summary.", "Neurology", "2016;87(4):419-425.", "10.1212/WNL.0000000000002790"),
 ("Narayanaswami P, Sanders DB, Wolfe G, et al. International consensus guidance for management of myasthenia gravis: 2020 update.", "Neurology", "2021;96(3):114-122.", "10.1212/WNL.0000000000011124"),
 ("Wolfe GI, Kaminski HJ, Aban IB, et al. Long-term effect of thymectomy plus prednisone versus prednisone alone in patients with non-thymomatous myasthenia gravis: 2-year extension of the MGTX randomised trial.", "Lancet Neurol", "2019;18(3):259-268.", "10.1016/S1474-4422(18)30392-2"),
 ("Kaminski HJ, Sikorski P, Coronel SI, Kusner LL. Myasthenia gravis: the future is here.", "J Clin Invest", "2024;134(12):e179742.", "10.1172/JCI179742"),
]

VID_BASE = sys.argv[3] if len(sys.argv) > 3 else "/videos/"
VIDEOS = {
  "subxifoidea": {"id": None, "local": "timectomia-subxifoidea", "yt": "https://www.youtube.com/shorts/MM3SPFpmpZo", "duracion": "PT58S", "subido": "2026-11-18", "formato": "9/16", "titulo": "Timectomía robótica subxifoidea", "texto": "Paciente en decúbito dorsal con tres brazos robóticos: cámara subxifoidea y un brazo pleural a cada lado en línea medioclavicular. Acceso subxifoideo y apertura pleural mediastínica bilateral, movilización en bloque del timoma sobre el pericardio, visión panorámica con preservación de ambos nervios frénicos, disección de la vena innominada y de los cuernos tímicos superiores, extracción subxifoidea en bolsa y control del lecho quirúrgico."},
}

FAQ = [
 ("¿La timectomía reemplaza el tratamiento de la miastenia?",
  "No. El tratamiento con el neurólogo continúa después de la cirugía. En el ensayo MGTX, la timectomía se sumó a la prednisona y permitió usar dosis menores."),
 ("¿Cuándo se nota el efecto de la timectomía?",
  "No es inmediato. En el ensayo MGTX el beneficio se observó dentro del primer año y se mantuvo a los 3 y a los 5 años de seguimiento."),
 ("¿Se opera la miastenia ocular o la seronegativa?",
  "No. La timectomía se indica en la miastenia gravis generalizada con anticuerpos contra el receptor de acetilcolina."),
 ("¿Cuántos días se hospitaliza el paciente?",
  "Depende de cada paciente. Algunos se van al día siguiente; otros se quedan un par de días más según el manejo de su miastenia."),
 ("¿Por qué por vía robótica y no por esternotomía?",
  "El consenso internacional considera que los abordajes endoscópicos y robóticos tienen un buen perfil de seguridad en centros con experiencia y que, en comparaciones entre estudios, logran resultados similares a los de la vía abierta. No hay ensayos aleatorizados que los comparen."),
]

# ---------- head ----------
head_end = src.index('<script type="application/ld+json"')
head = src[:head_end]
head = re.sub(r'<title>.*?</title>', f'<title>{TITLE}</title>', head)
head = re.sub(r'(<meta name="description" content=")[^"]*', r'\g<1>' + DESC, head)
head = re.sub(r'(<meta property="og:title" content=")[^"]*', r'\g<1>' + TITLE, head)
head = re.sub(r'(<meta property="og:description" content=")[^"]*', r'\g<1>' + DESC, head)
head = re.sub(r'(<meta property="og:url" content=")[^"]*', r'\g<1>' + URL, head)
head = re.sub(r'\s*<meta property="og:image" content="[^"]*" />', '', head)
head = head.replace('<meta property="og:url" content="' + URL + '" />', '<meta property="og:url" content="' + URL + '" />\n  <meta property="og:image" content="https://rats.cl/videos/timectomia-subxifoidea.jpg" />')
head = re.sub(r'(<link rel="canonical" href=")[^"]*', r'\g<1>' + URL, head)

blocks = re.findall(r'<script type="application/ld\+json">.*?</script>', src, re.S)
physician = [b for b in blocks if '"Physician"' in b][0]


webpage = {
 "@context": "https://schema.org", "@type": "MedicalWebPage",
 "@id": URL + "#webpage", "url": URL,
 "name": "Timectomía robótica en miastenia gravis",
 "description": DESC, "inLanguage": "es-CL",
 "about": [
   {"@type": "MedicalCondition", "name": "Miastenia gravis", "alternateName": ["Miastenia gravis generalizada"]},
   {"@type": "MedicalProcedure", "name": "Timectomía robótica", "alternateName": ["Timectomía extendida", "Timectomía subxifoidea"]}],
 "author": {"@id": "https://cirugiatoracica.cl/#david-lazo"},
 "reviewedBy": {"@id": "https://cirugiatoracica.cl/#david-lazo"},
 "lastReviewed": FECHA, "dateModified": FECHA,
 "specialty": "https://schema.org/Surgical",
 "isPartOf": {"@type": "WebSite", "@id": "https://rats.cl/#website", "url": "https://rats.cl/", "name": "rats.cl", "inLanguage": "es-CL"},
 "citation": [f"{a} {j}. {c}" for a, j, c, d in REFS],
}
faq_ld = {"@context": "https://schema.org", "@type": "FAQPage", "@id": URL + "#faq",
          "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}
ld = '<script type="application/ld+json">\n' + json.dumps(webpage, ensure_ascii=False, indent=2) + '\n  </script>'
for clave, v in VIDEOS.items():
    if v.get("local"):
        vo = {"@context": "https://schema.org", "@type": "VideoObject", "@id": f"{URL}#video-{clave}",
              "name": v["titulo"] + " | RATS", "description": v["texto"], "uploadDate": v["subido"] + "T00:00:00-03:00", "duration": v["duracion"],
              "thumbnailUrl": f"https://rats.cl/videos/{v['local']}.jpg", "contentUrl": f"https://rats.cl/videos/{v['local']}.mp4",
              "inLanguage": "es-CL", "author": {"@id": "https://cirugiatoracica.cl/#david-lazo"}, "isPartOf": {"@id": URL + "#webpage"}}
        ld += '\n  <script type="application/ld+json">\n' + json.dumps(vo, ensure_ascii=False, indent=2) + '\n  </script>'

ga_start = src.index('<!-- Google Analytics 4')
ga = src[ga_start:src.index('</head>')]
topbar = src[src.index('<body>'):src.index('<header')]
contact_footer = src[src.index('<section id="contacto"'):]

ld += '\n  <script type="application/ld+json">\n' + json.dumps(faq_ld, ensure_ascii=False, indent=2) + '\n  </script>'
# El bloque de firma de la plantilla se quita: scripts/firma.py lo vuelve a escribir con la fecha de esta página
contact_footer = re.sub(r'<!-- firma-rev -->.*?<!-- /firma-rev -->\n\n', '', contact_footer, flags=re.S)

# ---------- helpers ----------
H2 = "font-family:'Bebas Neue',sans-serif;font-size:clamp(28px,3.4vw,46px);line-height:1"
def sec(n, anchor, title, body, last=False):
    num = f'<span style="font-family:\'Bebas Neue\',sans-serif;font-size:34px;line-height:1;color:#C4500E">§{n}</span>\n        ' if n else ''
    border = '' if last else ';border-bottom:1px solid #0B0B0B'
    return f'''
    <section style="padding:32px 0{border}">
      <div id="{anchor}" style="display:flex;align-items:baseline;gap:16px;border-bottom:2px solid #0B0B0B;padding-bottom:8px;margin-bottom:24px;scroll-margin-top:60px">
        {num}<h2 style="{H2}">{title}</h2>
      </div>
{body}
    </section>
'''
P = lambda t, big=False: f'      <p style="font-size:{"17px;font-weight:500" if big else "16.5px"};max-width:920px;margin-bottom:14px">{t}</p>\n'
def ul(items):
    li = ''.join(f'<li style="font-size:16.5px;padding:10px 0 10px 22px;border-top:1px solid #0B0B0B;position:relative"><span style="position:absolute;left:0;top:10px;color:#C4500E;font-weight:700">—</span>{i}</li>' for i in items)
    return f'      <ul style="max-width:920px;margin:0 0 14px;padding-left:0;list-style:none">{li}</ul>\n'
sup = lambda *n: '<sup>' + ','.join(f'<a href="#ref-{i}" style="font-weight:700">{i}</a>' for i in n) + '</sup>'
LBL = "font-size:10.5px;font-weight:700;letter-spacing:0.18em;text-transform:uppercase"
H3 = "font-family:'Bebas Neue',sans-serif;font-size:clamp(30px,3vw,40px);line-height:1;margin-bottom:16px"

def columna(nombre, sub, items, anchor=None):
    aid = f' id="{anchor}"' if anchor else ''
    return f'''        <div{aid} style="flex:1 1 400px;max-width:600px;border-top:3px solid #0B0B0B;padding-top:14px;scroll-margin-top:60px">
          <p style="{LBL};color:#C4500E;margin-bottom:4px">{sub}</p>
          <h3 style="{H3}">{nombre}</h3>
{ul(items)}        </div>
'''

def bloque_video(clave, nombre):
    v = VIDEOS[clave]
    caja = f"position:relative;aspect-ratio:{v['formato']};border:2px solid #0B0B0B;background:#0B0B0B"
    if v.get("local"):
        n = v["local"]
        media = (f'<div style="{caja}"><video class="vid-auto" src="{VID_BASE}{n}.mp4" poster="{VID_BASE}{n}.jpg" muted loop playsinline preload="none" '
                 f'aria-label="{v["titulo"]} — Dr. David Lazo Pérez" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;display:block"></video></div>'
                 + (f'<p style="font-size:14px;margin-top:8px"><a href="{v["yt"]}" target="_blank" rel="noopener">Ver en YouTube →</a></p>' if v.get("yt") else ''))
    elif v["id"]:
        i = v["id"]
        media = (f'<div style="{caja}"><iframe class="yt-auto" src="https://www.youtube-nocookie.com/embed/{i}?rel=0&amp;playsinline=1&amp;mute=1&amp;loop=1&amp;playlist={i}&amp;enablejsapi=1" '
                 f'title="{v["titulo"]} — Dr. David Lazo Pérez" loading="lazy" allow="accelerometer; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" '
                 f'referrerpolicy="strict-origin-when-cross-origin" allowfullscreen style="position:absolute;inset:0;width:100%;height:100%;border:0"></iframe></div>'
                 f'<p style="font-size:14px;margin-top:8px"><a href="https://www.youtube.com/watch?v={i}" target="_blank" rel="noopener">Ver en YouTube →</a></p>')
    else:
        media = (f'<div style="{caja};display:flex;align-items:center;justify-content:center;background:repeating-linear-gradient(45deg,#EDEBE6,#EDEBE6 12px,#F6F5F1 12px,#F6F5F1 24px)">'
                 f'<p style="{LBL};color:#3A3A3A;background:#fff;border:1px solid #0B0B0B;padding:8px 12px">[ MAQUETA ] Pegar ID de YouTube</p></div>')
    ancho = "360px" if v["formato"] == "9/16" else "600px"
    return (f'        <div style="flex:1 1 320px;max-width:{ancho}">\n'
            f'          <p style="{LBL};color:#C4500E;margin-bottom:8px">{nombre}</p>\n'
            f'          {media}\n'
            f'          <p style="font-size:15px;margin-top:8px">{v["texto"]}</p>\n'
            f'        </div>\n')

AUTOPLAY_MP4 = """      <script>(function(){document.currentScript.parentNode.querySelectorAll('video.vid-auto').forEach(function(v){
      if(!('IntersectionObserver' in window)){v.setAttribute('controls','');return;}
      new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){v.preload='auto';var p=v.play();if(p&&p.catch)p.catch(function(){v.setAttribute('controls','');});}else{v.pause();}});},{threshold:0.5}).observe(v);});})();</script>
"""
AUTOPLAY = """      <script>(function(){document.currentScript.parentNode.querySelectorAll('iframe.yt-auto').forEach(function(f){if(!('IntersectionObserver' in window))return;
      function cmd(c){try{f.contentWindow.postMessage(JSON.stringify({event:'command',func:c,args:[]}),'*');}catch(e){}}
      var vis=false;f.addEventListener('load',function(){if(vis){cmd('mute');cmd('playVideo');}});
      new IntersectionObserver(function(es){es.forEach(function(e){vis=e.isIntersecting;if(vis){cmd('mute');cmd('playVideo');}else{cmd('pauseVideo');}});},{threshold:0.5}).observe(f);});})();</script>
"""

TD = 'style="padding:12px 14px;border-top:1px solid #0B0B0B;vertical-align:top"'
TH = 'style="text-align:left;padding:12px 14px;font-size:10.5px;letter-spacing:0.18em;text-transform:uppercase;background:#0B0B0B;color:#F6F5F1"'
def tabla(cab, filas, minw=640):
    th = ''.join(f'<th {TH}>{c}</th>' for c in cab)
    tb = ''.join('<tr>' + ''.join((f'<td {TD[:-1]};font-weight:700{";white-space:nowrap" if minw < 640 else ""}">{x}</td>' if k == 0 else f'<td {TD}>{x}</td>') for k, x in enumerate(f)) + '</tr>\n' for f in filas)
    return f'''      <div style="overflow-x:auto;border:2px solid #0B0B0B;background:#fff;margin:6px 0 14px"><table style="width:100%;border-collapse:collapse;font-size:15px;min-width:{minw}px"><thead><tr>{th}</tr></thead><tbody>
{tb}</tbody></table></div>
'''

def videos_en(*claves):
    vs = [VIDEOS[c] for c in claves if c in VIDEOS]
    if not vs: return ''
    return ('      <div style="display:flex;flex-wrap:wrap;gap:48px 224px;align-items:flex-start;justify-content:center;margin-top:24px">\n'
            + ''.join(bloque_video(c, VIDEOS[c]["titulo"]) for c in claves if c in VIDEOS) + '      </div>\n'
            + (AUTOPLAY if any(v["id"] for v in vs) else '') + (AUTOPLAY_MP4 if any(v.get("local") for v in vs) else ''))


SITE = "https://rats.cl"
# §1 Timo y miastenia gravis
s1 = (P("La miastenia gravis es una enfermedad autoinmune de la unión neuromuscular; en la mayoría de los pacientes los anticuerpos se dirigen contra el receptor de acetilcolina" + sup(1) + ". La timectomía, extirpación del timo con la grasa que lo rodea, se indica para mejorar la evolución clínica y reducir la necesidad de inmunoterapia y de hospitalizaciones por exacerbación" + sup(2) + ".", True) +
 ul([
   "Sin timoma: la timectomía es una cirugía electiva y se programa con la enfermedad estable" + sup(1, 2) + ".",
   "Con timoma: con raras excepciones, el tumor se reseca junto con todo el timo; la resección del timoma puede no mejorar la miastenia" + sup(1) + '. Ver <a href="/tumores-mediastino#anterosuperior">tumores del mediastino anterosuperior y del timo</a>.',
 ]) + figura(sup(4)))

# §2 A quién se indica
s2 = tabla(["Indicación", "Detalle"], [
   ("Miastenia gravis generalizada", "Con anticuerpos contra el receptor de acetilcolina, sin timoma"),
   ("Miastenia gravis con timoma", 'Resección del tumor junto con todo el timo' + sup(1) + '. Ver <a href="/tumores-mediastino#anterosuperior">tumores del mediastino anterosuperior y del timo</a>'),
   ("Edad", "No hay un límite de edad fijo; la evidencia de beneficio es más sólida en pacientes menores de 50 años, y en mayores la indicación se evalúa con el neurólogo" + sup(2)),
   ("No se indica", "Miastenia ocular, miastenia seronegativa y miastenia con anticuerpos anti-MuSK, LRP4 o agrina"),
   ("Embarazo", "La timectomía se posterga hasta después del embarazo" + sup(1)),
 ], minw=520)

# §4 Antes de operar
s4 = ul([
   "La indicación y el momento se deciden en conjunto con el neurólogo.",
   "Se opera con la enfermedad estable: el dolor y los factores mecánicos del postoperatorio pueden limitar la función respiratoria" + sup(1, 2) + ".",
   "Inmunoglobulina intravenosa o plasmaféresis: según cada paciente, en conjunto con el neurólogo. El consenso las indica antes de la cirugía en pacientes con disfunción bulbar significativa" + sup(1) + ".",
 ])

# §5 Timectomía extendida robótica
s5 = ('      <h3 style="' + H3 + '">Timectomía extendida</h3>\n' +
 ul([
   "Se reseca el timo completo con la grasa del mediastino anterosuperior: de un nervio frénico al otro y desde el diafragma hasta los polos tímicos en el cuello.",
   "Incluye la grasa pericardiofrénica y la de la ventana aortopulmonar, que pueden contener tejido tímico.",
 ]) +
 '      <h3 style="' + H3 + ';margin-top:22px">Vía subxifoidea</h3>\n' +
 ul([
   "Acceso robótico: nuestra vía preferente es la subxifoidea, ya que permite acceder a ambas cavidades pleurales y tener un manejo completo del mediastino y sus estructuras sin necesidad de una esternotomía o de reposicionar el robot.",
   "Insuflación de CO<sub>2</sub> para ampliar el espacio de trabajo.",
   "Se identifican y preservan ambos nervios frénicos.",
 ]) + videos_en("subxifoidea"))

# §6 Después de la cirugía
s6 = ul([
   "Hospitalización: depende de cada paciente. Algunos se van al día siguiente; otros se quedan un par de días más según el manejo de su miastenia.",
   "Todos los pacientes salen de pabellón con un drenaje, que se retira a las 24 horas.",
   "El tratamiento de la miastenia continúa con el neurólogo. En MGTX el beneficio de la timectomía se observó dentro del primer año y se mantuvo a 3 años" + sup(2) + " y a 5 años" + sup(3) + ".",
 ])

# Preguntas frecuentes (visibles; mismo texto que el FAQPage)
s7 = '      <div style="max-width:900px">\n' + ''.join(f'        <details style="border-bottom:1px solid #0B0B0B;padding:14px 0">\n          <summary style="cursor:pointer;list-style:none;font-size:17px;font-weight:700">{q}</summary>\n          <p style="font-size:15.5px;margin-top:10px">{a}</p>\n        </details>\n' for q, a in FAQ) + '      </div>\n'

refs = ''.join(f'        <li id="ref-{i}" style="margin:8px 0;scroll-margin-top:60px">{a} <em>{j}</em>. {c} <a href="https://doi.org/{d}" target="_blank" rel="noopener">DOI</a></li>\n' for i, (a, j, c, d) in enumerate(REFS, 1))
s8 = f'      <ol style="padding-left:22px;max-width:920px;font-size:14.5px">\n{refs}      </ol>\n'

NAVA = "font-family:'Public Sans',sans-serif;font-size:11px;font-weight:700;letter-spacing:0.16em;text-transform:uppercase;padding:14px 18px;display:block;text-decoration:none;border-right:1px solid #333;color:#F6F5F1"
nav_items = [("https://rats.cl", "← rats.cl", True), ("#indicaciones", "Indicaciones", False), ("#tecnica", "Técnica", False), ("#postoperatorio", "Postoperatorio", False), ("#preguntas", "Preguntas", False)]
nav = ''.join(f'<a href="{h}" style="{NAVA}{";color:#9A9A9A" if g else ""}" class="hv4">{t}</a>\n        ' for h, t, g in nav_items)

body = f'''{topbar}<header style="border-bottom:3px solid #0B0B0B">
      <div style="max-width:1280px;margin:0 auto;padding:20px 24px 0;display:flex;flex-wrap:wrap;align-items:flex-end;justify-content:space-between;gap:16px">
        <div>
          <p style="font-size:10.5px;font-weight:700;letter-spacing:0.2em;text-transform:uppercase;color:#C4500E;margin-bottom:6px"><a href="https://rats.cl" style="color:#C4500E">RATS</a> · <a href="/tumores-mediastino" style="color:#C4500E">Mediastino</a> · Dr. David Lazo Pérez</p>
          <h1 style="font-family:'Bebas Neue',sans-serif;font-size:clamp(46px,7.5vw,112px);line-height:0.86;letter-spacing:0.005em">Timectomía en miastenia gravis</h1>
        </div>
        <a href="#contacto" style="background:#C4500E;color:#fff;font-size:11px;font-weight:700;letter-spacing:0.16em;text-transform:uppercase;padding:14px 18px;margin-bottom:8px" class="hv5">Agendar consulta</a>
      </div>
      <div style="max-width:1280px;margin:0 auto;padding:14px 24px 0">
        <p style="font-size:13px;border-top:1px solid #0B0B0B;padding-top:10px;padding-bottom:14px">Timectomía robótica subxifoidea en miastenia gravis generalizada: indicaciones, preparación con el neurólogo, técnica y postoperatorio.</p>
      </div>
    </header>
    <nav aria-label="Timectomía en miastenia gravis" style="position:sticky;top:0;z-index:50;background:#0B0B0B;color:#F6F5F1">
      <div style="max-width:1280px;margin:0 auto;padding:0 24px;display:flex;flex-wrap:wrap;align-items:stretch">
        {nav}</div>
    </nav>
    <main style="max-width:1280px;margin:0 auto;padding:0 24px">
{sec(1, "timo", "Timo y miastenia gravis", s1)}{sec(2, "indicaciones", "A quién se indica", s2)}{sec(3, "antes", "Antes de operar", s4)}{sec(4, "tecnica", "Timectomía extendida robótica", s5)}{sec(5, "postoperatorio", "Después de la cirugía", s6)}{sec(6, "preguntas", "Preguntas frecuentes", s7)}{sec(None, "referencias", "Referencias", s8, last=True)}  </main>
'''
out = head + physician + '\n  ' + ld + '\n' + ga + '</head>\n' + body + contact_footer
open(sys.argv[2], 'w', encoding='utf-8').write(out)
print(len(TITLE), len(DESC), len(out))
