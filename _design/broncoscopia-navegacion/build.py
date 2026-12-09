#!/usr/bin/env python3
"""Genera broncoscopia.cl/navegacion a partir de la plantilla /intervencional.

Uso: python3 _design/broncoscopia-navegacion/build.py dist/broncoscopia/intervencional.html dist/broncoscopia/navegacion.html
Después: scripts/firma.py, entidad.py, youtube.py, wikidata.py, lastmod.py, audit.py.

Reglas de David (9-dic-2026): sin marcas de la industria; CLC solo como afiliación
(nunca en el texto clínico); diagnóstico y cirugía en tiempos distintos (un solo
acto es la meta, no la realidad). Tecnologías que usa: navegación electromagnética,
CBCT en pabellón, fluoroscopía aumentada, EBUS radial. No broncoscopía robótica.
Editar este script, no el HTML.
"""
import json
import re
import sys

SRC, DST = sys.argv[1], sys.argv[2]
URL = "https://broncoscopia.cl/navegacion"
FECHA = "2026-12-09"
TITLE = "Biopsia de nódulo por navegación · Dr. David Lazo Pérez"
DESC = ("Criobiopsia de nódulo pulmonar periférico guiada por navegación electromagnética, "
        "EBUS radial, CBCT y fluoroscopía aumentada. Dr. David Lazo Pérez.")
H1 = "Biopsia de nódulo pulmonar <em>por navegación broncoscópica</em>"

FAQ = [
    ("¿Qué es la broncoscopía con navegación?",
     "Es una broncoscopía en la que un sistema de guía, planificado sobre la tomografía del paciente, "
     "conduce los instrumentos por los bronquios hasta un nódulo de la periferia del pulmón, fuera del "
     "alcance de la broncoscopía convencional, para tomar una biopsia."),
    ("¿Cuándo se indica?",
     "Cuando un nódulo tiene una probabilidad de cáncer que justifica obtener tejido y el resultado de la "
     "biopsia va a cambiar la conducta: operar, tratar con otra modalidad o seguir con controles. La decisión "
     "considera el tamaño y aspecto del nódulo, el riesgo del paciente y su preferencia."),
    ("¿El diagnóstico y la cirugía se hacen en el mismo procedimiento?",
     "No. Hoy se realizan en tiempos distintos: primero la biopsia y la etapificación; con el resultado se "
     "decide el tratamiento y, si corresponde, la cirugía se programa después."),
    ("¿Qué riesgos tiene?",
     "Los más frecuentes son el neumotórax y el sangrado bronquial. En el estudio multicéntrico NAVIGATE "
     "(1.215 pacientes), el neumotórax que requirió hospitalización o drenaje ocurrió en el 2,9 % y el "
     "sangrado de grado 2 o mayor en el 1,5 %. La criobiopsia se asocia a más sangrado moderado que la "
     "biopsia con pinza, sin diferencia en neumotórax."),
    ("¿Qué pasa si la biopsia no es concluyente?",
     "Una biopsia sin diagnóstico no descarta cáncer. Según el caso, se repite el procedimiento, se indica "
     "una biopsia percutánea, un control con tomografía o la resección quirúrgica del nódulo con fines "
     "diagnósticos y terapéuticos."),
]

EVID = [
    ("Folch et al., NAVIGATE (2019)", "1.215 pacientes, 29 centros",
     "Navegación electromagnética (fluoroscopía en 91 %, EBUS radial en 57 %)",
     "Rendimiento diagnóstico a 12 meses 73 %", "Neumotórax grado ≥2: 2,9 %",
     "https://doi.org/10.1016/j.jtho.2018.11.013", "J Thorac Oncol 2019;14(3):445-58"),
    ("Kops et al. (2023)", "95 estudios, 10.682 nódulos", "Metaanálisis de broncoscopía con navegación",
     "70,9 % global; 77,5 % con técnicas que suman imagen avanzada (CBCT, entre otras) frente a 68,8 %",
     "Neumotórax 2,5 %", "https://doi.org/10.1016/j.lungcan.2023.107196", "Lung Cancer 2023;180:107196"),
    ("Pritchett et al. (2018)", "75 pacientes, 93 lesiones",
     "Navegación electromagnética + CBCT + fluoroscopía aumentada", "Rendimiento por lesión 83,7 %",
     "Neumotórax 4 %", "https://doi.org/10.1097/LBR.0000000000000536",
     "J Bronchology Interv Pulmonol 2018;25(4):274-82"),
    ("Cicenia et al. (2021)", "55 pacientes, multicéntrico",
     "Fluoroscopía aumentada con confirmación por EBUS radial",
     "Localización 93 %; rendimiento el día del procedimiento 75,4 %", "—",
     "https://doi.org/10.1097/LBR.0000000000000722", "J Bronchology Interv Pulmonol 2021;28(2):116-23"),
    ("Sryma et al. (2023)", "9 estudios, 300 pacientes", "Metaanálisis de criobiopsia transbronquial guiada por EBUS radial en lesiones periféricas",
     "Rendimiento 77 % (pinza 72 %)", "Complicaciones mayores 1,8 %",
     "https://doi.org/10.1016/j.pulmoe.2020.12.006", "Pulmonology 2023;29(1):50-64"),
    ("Giri et al. (2022)", "39 estudios, 3.586 biopsias", "Metaanálisis de criobiopsia frente a pinza",
     "En lesiones periféricas, mayor rendimiento con criobiopsia (OR 1,70) y muestras de mayor tamaño",
     "Más sangrado moderado a grave (OR 2,17); neumotórax sin diferencia",
     "https://doi.org/10.3389/fmed.2022.840702", "Front Med 2022;9:840702"),
    ("Ali et al. (2017)", "57 estudios, 7.872 lesiones", "Metaanálisis de EBUS radial",
     "Rendimiento 70,6 %; mayor en lesiones >2 cm y con signo del bronquio",
     "Complicaciones 2,8 %", "https://doi.org/10.1111/resp.12980", "Respirology 2017;22(3):443-53"),
]

ICO = {
    "nav": '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M15.5 8.5 13 13l-4.5 2.5L11 11z"/></svg>',
    "us": '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="2"/><path d="M8 8a5.7 5.7 0 0 0 0 8M16 8a5.7 5.7 0 0 1 0 8M5 5a10 10 0 0 0 0 14M19 5a10 10 0 0 1 0 14"/></svg>',
    "ct": '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 12a8 8 0 0 1 16 0"/><path d="M12 4v3M4 12h3M17 12h3"/><rect x="8" y="14" width="8" height="5" rx="1"/></svg>',
    "fl": '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="4" width="18" height="14" rx="2"/><circle cx="14" cy="10" r="2.5"/><path d="M6 15l4-4"/></svg>',
}


def adv(icon, h, p):
    return (f'<div class="adv-item"><span class="adv-icon">{ICO[icon]}</span><div><h5>{h}</h5>'
            f'<p>{p}</p></div></div>')


def evid_rows():
    out = []
    for est, n, mod, res, seg, doi, cita in EVID:
        out.append(f'<tr><td><a href="{doi}" target="_blank" rel="noopener">{est}</a><br>'
                   f'<span style="font-size:.75rem;color:var(--muted)">{cita}</span></td>'
                   f'<td>{n}</td><td>{mod}</td><td>{res}</td><td>{seg}</td></tr>')
    return "\n".join(out)


def faq_html():
    items = []
    for q, a in FAQ:
        items.append(f'<div style="border-bottom:1px solid var(--border,#E2E3E3);padding:1.1rem 0">'
                     f'<h3 style="font-size:1rem;font-weight:700;margin:0 0 .4rem">{q}</h3>'
                     f'<p style="margin:0;line-height:1.65">{a}</p></div>')
    return "\n".join(items)


MAIN = f'''  <!-- ──────────── HERO ──────────── -->
  <section class="hero">
    <div class="hero-inner">
      <p class="hero-eyebrow">Diagnóstico del nódulo periférico · Dr. David Lazo Pérez</p>
      <h1 class="hero-h1">{H1}</h1>
      <p class="hero-sub">
        Los nódulos de la periferia del pulmón suelen quedar fuera del alcance de la broncoscopía convencional. La navegación guía los instrumentos por los bronquios hasta la lesión, la imagen en el pabellón confirma que la muestra se toma desde dentro de ella y, siempre que es posible, la muestra se obtiene por criobiopsia.
      </p>
      <div class="hero-chips">
        <span class="hero-chip on">Navegación electromagnética</span>
        <span class="hero-chip on">EBUS radial</span>
        <span class="hero-chip on">CBCT en pabellón</span>
        <span class="hero-chip on">Fluoroscopía aumentada</span>
        <span class="hero-chip on">Criobiopsia</span>
      </div>
    </div>
  </section>

  <!-- ──────────── MAIN LAYOUT ──────────── -->
  <div class="page-body">

    <aside class="sidebar">
      <div class="sidebar-group">
        <p class="sidebar-label">En esta sección</p>
        <a class="sidebar-item active" href="#nodulo"><span class="sidebar-dot"></span> El nódulo periférico</a>
        <a class="sidebar-item" href="#indicaciones"><span class="sidebar-dot"></span> Cuándo se indica</a>
        <a class="sidebar-item" href="#tecnica"><span class="sidebar-dot"></span> Cómo se realiza</a>
        <a class="sidebar-sub" href="#tecnica">Criobiopsia del nódulo</a>
        <a class="sidebar-item" href="#despues"><span class="sidebar-dot"></span> Después de la biopsia</a>
        <a class="sidebar-item" href="#evidencia"><span class="sidebar-dot"></span> Evidencia</a>
        <a class="sidebar-item" href="#preguntas"><span class="sidebar-dot"></span> Preguntas frecuentes</a>
      </div>
    </aside>

    <div class="content">

      <section class="sec" id="nodulo">
        <p class="sec-eyebrow"><span class="sec-eyebrow-num">1</span> Diagnóstico</p>
        <h2 class="sec-h2">El nódulo pulmonar periférico</h2>
        <p class="sec-lead">
          La broncoscopía convencional llega con visión directa hasta los bronquios centrales. Un nódulo pequeño en la periferia del pulmón está más allá de lo que el broncoscopio puede ver, y sin guía la pinza avanza a ciegas.
        </p>
        <p>Frente a un nódulo sospechoso las alternativas habituales son la biopsia percutánea guiada por tomografía, el control con tomografías seriadas o la resección quirúrgica. La broncoscopía con navegación agrega una vía endoscópica que llega por dentro de los bronquios y que, en la misma anestesia, puede complementarse con la etapificación del mediastino por <a href="/ebus">EBUS</a>.</p>
        <p>La evaluación del nódulo antes de decidir una biopsia está descrita en <a href="https://cancerpulmonar.cl/nodulo-pulmonar">cancerpulmonar.cl · Nódulos pulmonares</a>.</p>
      </section>

      <section class="sec sec-alt" id="indicaciones">
        <p class="sec-eyebrow"><span class="sec-eyebrow-num">2</span> Indicación</p>
        <h2 class="sec-h2">Cuándo se indica</h2>
        <p class="sec-lead">
          La guía del American College of Chest Physicians propone decidir según la probabilidad de cáncer, la información que aportan las imágenes, los riesgos de cada alternativa y la preferencia del paciente.
        </p>
        <div class="adv-list">
          {adv("nav", "Nódulo sospechoso fuera del alcance convencional", "Lesión periférica cuya probabilidad de cáncer justifica obtener tejido antes de decidir el tratamiento.")}
          {adv("us", "Cuando el resultado cambia la conducta", "La biopsia se indica si su resultado va a definir entre cirugía, otro tratamiento o seguimiento.")}
          {adv("ct", "Paciente con riesgo quirúrgico o de biopsia percutánea", "Cuando la función pulmonar, el enfisema o la ubicación del nódulo hacen preferible una vía endoscópica.")}
          {adv("fl", "Diagnóstico y etapificación en una sola anestesia", "La biopsia del nódulo y el EBUS del mediastino pueden realizarse en el mismo procedimiento diagnóstico.")}
        </div>
        <p style="font-size:.8rem;color:var(--muted);margin-top:1rem">Referencia: Gould MK et al. Evaluation of individuals with pulmonary nodules: when is it lung cancer? Chest 2013;143(5 Suppl):e93S-e120S. <a href="https://doi.org/10.1378/chest.12-2351" target="_blank" rel="noopener">doi:10.1378/chest.12-2351</a></p>
      </section>

      <section class="sec" id="tecnica">
        <p class="sec-eyebrow"><span class="sec-eyebrow-num">3</span> Técnica</p>
        <h2 class="sec-h2">Cómo se realiza</h2>
        <p class="sec-lead">
          Se combinan cuatro tecnologías para llegar al nódulo, confirmar la posición y corregirla; luego se toma la muestra.
        </p>
        <div class="adv-list">
          {adv("nav", "1 · Navegación electromagnética", "Sobre la tomografía del paciente se planifica la ruta bronquial hasta el nódulo. Durante la broncoscopía, un campo electromagnético localiza la punta del catéter y la guía por esa ruta.")}
          {adv("us", "2 · EBUS radial", "Una sonda de ultrasonido en miniatura, introducida por el catéter, muestra si el instrumento quedó dentro del nódulo o junto a él antes de tomar la muestra.")}
          {adv("ct", "3 · CBCT en pabellón", "Un arco en C gira alrededor del paciente y reconstruye una imagen tridimensional del tórax con el broncoscopio ya dentro. Muestra la anatomía tal como está en ese momento y permite corregir la posición.")}
          {adv("fl", "4 · Fluoroscopía aumentada", "El nódulo, segmentado en la imagen tridimensional, se proyecta sobre la fluoroscopía en tiempo real. Los instrumentos se dirigen hacia una lesión que en la radiografía simple no siempre se ve.")}
        </div>
        <h3 style="font-size:1.15rem;font-weight:800;margin:2rem 0 .5rem">Criobiopsia del nódulo</h3>
        <p>Con la posición confirmada, en nuestra práctica siempre que la lesión lo permite se obtiene una <strong>criobiopsia</strong>: una criosonda introducida hasta el nódulo congela el tejido y lo extrae en un solo fragmento, de mayor tamaño que el que se obtiene con pinza. Se complementa con pinza, aguja o cepillo según el caso. La técnica de la criosonda se describe en <a href="/intervencional#crioterapia">crioterapia</a>.</p>
        <p>En los metaanálisis, la criobiopsia de lesiones periféricas obtiene muestras más grandes y un rendimiento igual o mayor que la pinza, con más sangrado moderado y sin diferencia en neumotórax (ver evidencia).</p>
        <p>Cuando corresponde, en la misma anestesia se estudian los ganglios del mediastino con EBUS.</p>
      </section>

      <section class="sec sec-alt" id="despues">
        <p class="sec-eyebrow"><span class="sec-eyebrow-num">4</span> Resultado</p>
        <h2 class="sec-h2">Después de la biopsia</h2>
        <p class="sec-lead">
          El diagnóstico y la cirugía se realizan hoy en tiempos distintos.
        </p>
        <p>Con el informe de anatomía patológica y la etapificación, el caso se discute y se define el tratamiento. Si la indicación es quirúrgica, la resección se programa después: cuña, segmentectomía o lobectomía, por <a href="https://videotoracoscopia.cl/cirugia-nodulo-pulmonar">videotoracoscopía</a> o con <a href="https://rats.cl/resecciones">cirugía robótica</a>.</p>
        <p>Una biopsia sin diagnóstico no descarta cáncer: según el caso se repite el procedimiento, se indica una biopsia percutánea, un control con tomografía o la resección del nódulo.</p>
      </section>

      <section class="sec" id="evidencia">
        <p class="sec-eyebrow"><span class="sec-eyebrow-num">5</span> Evidencia</p>
        <h2 class="sec-h2">Evidencia</h2>
        <div style="overflow-x:auto">
          <table class="crio-ev-table">
            <thead><tr><th>Estudio (año)</th><th>N</th><th>Modalidad</th><th>Resultado principal</th><th>Seguridad</th></tr></thead>
            <tbody>
{evid_rows()}
            </tbody>
          </table>
        </div>
        <p style="font-size:.8rem;color:var(--muted);margin-top:.75rem">El rendimiento diagnóstico varía según el tamaño del nódulo, la presencia de un bronquio que llega a la lesión y la definición usada en cada estudio.</p>
      </section>

      <section class="sec sec-alt" id="preguntas">
        <p class="sec-eyebrow"><span class="sec-eyebrow-num">6</span> Preguntas</p>
        <h2 class="sec-h2">Preguntas frecuentes</h2>
{faq_html()}
      </section>

    </div>
  </div>

'''


def main():
    s = open(SRC, encoding="utf-8").read()
    old_title = re.search(r"<title>(.*?)</title>", s).group(1)
    old_desc = re.search(r'<meta name="description" content="(.*?)"', s).group(1)
    s = s.replace(old_title, TITLE).replace(old_desc, DESC)
    s = s.replace("https://broncoscopia.cl/intervencional", URL)
    s = s.replace('content="https://broncoscopia.cl/imgs/rigida-ilustracion.jpg"',
                  'content="https://broncoscopia.cl/imgs/foto-dr-lazo.jpg"')
    s = re.sub(r'<meta name="keywords" content=".*?"',
               '<meta name="keywords" content="navegación broncoscópica, biopsia de nódulo pulmonar, '
               'EBUS radial, CBCT, fluoroscopía aumentada, Dr David Lazo, Santiago Chile"', s)
    s = s.replace('"name": "Broncoscopía Intervencional de la Vía Aérea"',
                  '"name": "Biopsia de nódulo pulmonar por navegación broncoscópica"')
    s = re.sub(r'"lastReviewed": "[0-9-]+"', f'"lastReviewed": "{FECHA}"', s)
    s = re.sub(r'"dateModified": "[0-9-]+"', f'"dateModified": "{FECHA}"', s)
    faq_ld = {"@context": "https://schema.org", "@type": "FAQPage", "@id": URL + "#faq",
              "mainEntity": [{"@type": "Question", "name": q,
                              "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}
    s = s.replace("<link rel=\"preconnect\" href=\"https://fonts.googleapis.com\" />",
                  '<script type="application/ld+json">\n' + json.dumps(faq_ld, ensure_ascii=False, indent=2)
                  + "\n  </script>\n<link rel=\"preconnect\" href=\"https://fonts.googleapis.com\" />", 1)
    # Menú: Navegación como página actual
    s = s.replace('<li><a href="/intervencional" aria-current="page">Intervencional</a></li>',
                  '<li><a href="/intervencional">Intervencional</a></li>\n'
                  '      <li><a href="/navegacion" aria-current="page">Navegación</a></li>')
    a = s.index("  <!-- ──────────── HERO ──────────── -->")
    b = s.index("  <!-- DR. LAZO BIO -->")
    s = s[:a] + MAIN + s[b:]
    s = s.replace("</head>", '<style id="navegacion">.content .sec>p:not(.sec-lead):not(.sec-eyebrow){margin:1.1rem 0 0;line-height:1.7;max-width:72ch}.content .adv-list+p{margin-top:1.5rem}</style>\n</head>', 1)
    # La firma la reescribe scripts/firma.py con lastReviewed
    open(DST, "w", encoding="utf-8").write(s)


main()
