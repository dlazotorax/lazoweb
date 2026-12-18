#!/usr/bin/env python3
"""Genera dist/cancerpulmonar/me-pueden-operar.html desde la plantilla de /nodulo-pulmonar.
Texto validado con David el 18-dic-2026 (práctica: test de marcha de 6 min y luego TCP;
4 semanas sin fumar y prehabilitación en pacientes límite; drenaje 12-24 h; hospitalización 3 días; actividad a la semana;
SBRT solo nombrada). Uso: python3 _design/cancerpulmonar-operabilidad/build.py (desde la raíz).
Después: firma.py, entidad.py, youtube.py, wikidata.py, lastmod.py, audit.py.
"""
import json, re, html, pathlib
D = pathlib.Path('dist/cancerpulmonar')
T = (D / 'nodulo-pulmonar.html').read_text(encoding='utf-8')
URL = 'https://cancerpulmonar.cl/me-pueden-operar'
TITLE = '¿Me pueden operar de cáncer pulmonar? · Dr. David Lazo Pérez'
H1 = '¿Me pueden operar del cáncer de pulmón?'
DESC = 'Operabilidad en cáncer de pulmón: estadio, VEF1 y DLCO posoperatorios predichos (fórmula), prueba de esfuerzo, riesgo cardíaco y alternativas si no se opera.'
FECHA = '2026-12-18'

def ref(n): return f'<sup class="ref"><a href="#ref-{n}">{n}</a></sup>'

FAQ = [
 ('¿Soy demasiado mayor para operarme?',
  'La edad por sí sola no es criterio de selección para cirugía. En mayores de 70 y de 80 años se aplica el mismo algoritmo de evaluación cardiopulmonar; el riesgo depende más de las comorbilidades que de la edad.'),
 ('Tengo enfisema o EPOC, ¿me pueden operar?',
  'Depende del VEF1 y la DLCO posoperatorios predichos y, si son límite, de la prueba de ejercicio. En tumores pequeños, una resección sublobar puede preservar parénquima.'),
 ('¿Qué exámenes me van a pedir antes de la cirugía?',
  'Estadificación: TAC, PET-CT y, ante ganglios mediastínicos sospechosos, EBUS. Operabilidad: espirometría con DLCO, estratificación del riesgo cardiovascular y, según los valores predichos, test de marcha de 6 minutos o prueba de esfuerzo cardiopulmonar.'),
 ('Si no me pueden operar, ¿qué alternativas hay?',
  'En tumores periféricos precoces sin compromiso ganglionar, la radioterapia estereotáctica corporal (SBRT). En estadios más avanzados, tratamiento sistémico o multimodal.'),
]

REFS = [
 'Brunelli A, Kim AW, Berger KI, Addrizzo-Harris DJ. Physiologic evaluation of the patient with lung cancer being considered for resectional surgery: Diagnosis and management of lung cancer, 3rd ed: American College of Chest Physicians evidence-based clinical practice guidelines. <em>Chest</em>. 2013;143(5 Suppl):e166S-e190S. <a href="https://doi.org/10.1378/chest.12-2395" target="_blank" rel="noopener">DOI</a>',
 'Brunelli A, Charloux A, Bolliger CT, et al. ERS/ESTS clinical guidelines on fitness for radical therapy in lung cancer patients (surgery and chemo-radiotherapy). <em>Eur Respir J</em>. 2009;34(1):17-41. <a href="https://doi.org/10.1183/09031936.00184308" target="_blank" rel="noopener">DOI</a>',
 'Brunelli A, Varela G, Salati M, et al. Recalibration of the revised cardiac risk index in lung resection candidates. <em>Ann Thorac Surg</em>. 2010;90(1):199-203. <a href="https://doi.org/10.1016/j.athoracsur.2010.03.042" target="_blank" rel="noopener">DOI</a>',
 'Batchelor TJP, Rasburn NJ, Abdelnour-Berchtold E, et al. Guidelines for enhanced recovery after lung surgery: recommendations of the Enhanced Recovery After Surgery (ERAS®) Society and the European Society of Thoracic Surgeons (ESTS). <em>Eur J Cardiothorac Surg</em>. 2019;55(1):91-115. <a href="https://doi.org/10.1093/ejcts/ezy301" target="_blank" rel="noopener">DOI</a>',
 'Timmerman R, Paulus R, Galvin J, et al. Stereotactic body radiation therapy for inoperable early stage lung cancer. <em>JAMA</em>. 2010;303(11):1070-1076. <a href="https://doi.org/10.1001/jama.2010.261" target="_blank" rel="noopener">DOI</a>',
]

BODY = f'''<main id="main-content">
<div class="wrap">
  <div class="crumbs"><a href="/">Inicio</a> › <a href="/tratamiento">Tratamiento</a> › <span class="current">¿Me pueden operar?</span></div>
  <div class="hero">
    <div class="hero-tag">Operabilidad</div>
    <h1>{H1}</h1>
    <p>La indicación quirúrgica en el cáncer de pulmón exige responder dos preguntas independientes: si el tumor es resecable según su estadio, y si el paciente tiene la reserva funcional para tolerar la resección planificada.</p>
  </div>
</div>

<section class="section"><div class="wrap">
  <h2 class="h2">Resecabilidad y operabilidad</h2>
  <div class="grid">
    <div class="outline">
      <div class="box-title">1. ¿El tumor se puede operar?</div>
      <p>Resecabilidad: depende del estadio TNM (tamaño y extensión del tumor, compromiso ganglionar y metástasis). Se define con TAC, PET-CT y, ante ganglios mediastínicos sospechosos, EBUS.</p>
    </div>
    <div class="outline alt">
      <div class="box-title">2. ¿El paciente tolera la cirugía?</div>
      <p>Operabilidad: depende de la función pulmonar posoperatoria predicha, del riesgo cardiovascular y de las comorbilidades.</p>
    </div>
  </div>
  <p class="after">Un tumor resecable en un paciente sin reserva funcional suficiente, o un paciente apto con un tumor irresecable, se orienta a otro tratamiento. La decisión se toma con el estudio completo, en comité multidisciplinario.</p>
</div></section>

<section class="section"><div class="wrap">
  <h2 class="h2">El estadio: ¿el tumor se puede operar?</h2>
  <ul class="list">
    <li><strong>Estadios I y II:</strong> la resección anatómica con linfadenectomía es el tratamiento de elección en el paciente operable.</li>
    <li><strong>Estadio III:</strong> indicación individualizada, a menudo con tratamiento sistémico de inducción.</li>
    <li><strong>Estadio IV:</strong> en general, tratamiento sistémico.</li>
  </ul>
  <p class="after">La estadificación mediastínica se completa antes de la cirugía. Detalle en <a href="/etapificacion">etapificación</a>, <a href="/tratamiento#cirugia">tratamiento según estadio</a> y <a href="https://broncoscopia.cl/ebus">EBUS</a>.</p>
</div></section>

<section class="section"><div class="wrap">
  <h2 class="h2">Función pulmonar: VEF1 y DLCO posoperatorios predichos</h2>
  <p class="lead">La evaluación funcional parte con la espirometría (VEF1) y la capacidad de difusión de monóxido de carbono (DLCO), expresadas en porcentaje del valor teórico. A partir de ellas se estima la función que quedará tras la resección (valores posoperatorios predichos, «ppo»).{ref(1)}</p>
  <div class="grid">
    <div class="outline">
      <div class="box-title">Lobectomía o resección sublobar (método anatómico)</div>
      <p><strong>VEF1 ppo = VEF1 preoperatorio × (1 − y/z)</strong></p>
      <p><em>y</em> = segmentos funcionales (no obstruidos) que se resecan · <em>z</em> = total de segmentos funcionales.</p>
      <p>Ambos pulmones suman 19 segmentos: 10 en el derecho (superior 3, medio 2, inferior 5) y 9 en el izquierdo (superior 5, inferior 4).{ref(1)}</p>
    </div>
    <div class="outline alt">
      <div class="box-title">Neumonectomía (método de perfusión)</div>
      <p><strong>VEF1 ppo = VEF1 preoperatorio × (1 − fracción de la perfusión total del pulmón resecado)</strong></p>
      <p>La fracción se obtiene con una cintigrafía de perfusión pulmonar.{ref(1)}</p>
    </div>
  </div>
  <p class="after">La DLCO ppo se calcula con las mismas fórmulas.{ref(1)}</p>
</div></section>

<section class="section"><div class="wrap">
  <h2 class="h2">Estratificación del riesgo</h2>
  <div class="grid">
    <div class="outline">
      <div class="box-title">VEF1 ppo y DLCO ppo &gt; 60 %</div>
      <p>Riesgo bajo para resección anatómica. No requiere más estudio funcional.{ref(1)}</p>
    </div>
    <div class="outline">
      <div class="box-title">Alguno entre 30 % y 60 %</div>
      <p>Prueba de ejercicio de baja complejidad como tamizaje. En la práctica del Dr. David Lazo Pérez, el <strong>test de marcha de 6 minutos</strong>.</p>
    </div>
    <div class="outline alt">
      <div class="box-title">Alguno &lt; 30 %, o tamizaje no satisfactorio</div>
      <p><strong>Prueba de esfuerzo cardiopulmonar</strong> con consumo máximo de oxígeno (VO2 máx). VO2 máx &gt; 20 mL/kg/min o &gt; 75 % del teórico: riesgo bajo. VO2 máx &lt; 10 mL/kg/min o &lt; 35 % del teórico: riesgo alto de mortalidad y discapacidad a largo plazo tras una resección anatómica mayor.{ref(1)}</p>
    </div>
  </div>
  <p class="after">Con función límite, en tumores pequeños puede plantearse una resección sublobar (<a href="/tratamiento#cirugia">segmentectomía o cuña</a>) para preservar parénquima.</p>
</div></section>

<section class="section"><div class="wrap">
  <h2 class="h2">Riesgo cardiovascular</h2>
  <p class="lead">La evaluación cardiológica precede a la funcional. Se usa el índice de riesgo cardíaco recalibrado para cirugía torácica (ThRCRI), que pondera enfermedad cerebrovascular (1,5 puntos), cardiopatía isquémica (1,5), enfermedad renal (1) y neumonectomía (1,5). Con puntaje bajo se continúa con el estudio funcional; con puntaje alto, se solicita evaluación cardiológica antes de decidir.{ref(3)}</p>
</div></section>

<section class="section"><div class="wrap">
  <h2 class="h2">Edad y optimización preoperatoria</h2>
  <p class="lead">La edad por sí sola no es criterio de selección para cirugía. En mayores de 70 y de 80 años, la reserva cardiopulmonar se evalúa con el mismo algoritmo; el mayor riesgo observado se explica más por las comorbilidades que por la edad.{ref(2)}</p>
  <ul class="list">
    <li><strong>Cese del tabaquismo:</strong> idealmente 4 semanas antes de la cirugía.</li>
    <li><strong>Prehabilitación</strong> (entrenamiento físico y soporte nutricional), sobre todo en pacientes con función límite.</li>
  </ul>
  <p class="after">Ambas medidas forman parte de las recomendaciones de recuperación acelerada en cirugía pulmonar (ERAS/ESTS).{ref(4)}</p>
</div></section>

<section class="section"><div class="wrap">
  <h2 class="h2">Posoperatorio</h2>
  <p class="lead">Con cirugía mínimamente invasiva (<a href="https://videotoracoscopia.cl">videotoracoscopía</a> o <a href="https://rats.cl/resecciones/lobectomia">robótica</a>), la hospitalización habitual es de 3 días, el drenaje pleural se retira entre las 12 y las 24 horas y el paciente retoma su actividad a la semana.</p>
</div></section>

<section class="section"><div class="wrap">
  <h2 class="h2">Si no me pueden operar</h2>
  <p class="lead">En el paciente médicamente inoperable con tumor periférico precoz sin compromiso ganglionar, la alternativa es la radioterapia estereotáctica corporal (SBRT).{ref(5)} En estadios más avanzados, el tratamiento es sistémico o multimodal. Detalle en <a href="/tratamiento">tratamiento</a>.</p>
</div></section>

<section class="section" id="referencias"><div class="wrap">
  <h2 class="h2">Referencias</h2>
<ol class="refs">
''' + ''.join(f'    <li id="ref-{i}">{r}</li>\n' for i, r in enumerate(REFS, 1)) + '''  </ol>
</div></section>

<section class="section"><div class="wrap">
  <div class="pager">
    <a href="/etapificacion"><div class="k">← Anterior</div><div class="t">Etapificación</div></a>
    <a href="/tratamiento" class="next"><div class="k">Siguiente →</div><div class="t">Tratamiento</div></a>
  </div>
</div></section>
</main>
'''

E = html.escape
s = T
# metas
for a, b in [('Nódulo pulmonar: ¿es cáncer? · Dr. David Lazo Pérez', TITLE),
             ('Nódulo pulmonar en el TAC: la mayoría no es cáncer. Cómo se estima el riesgo, cuándo basta controlar (Fleischner 2017) y cuándo biopsiar u operar.', DESC),
             ('https://cancerpulmonar.cl/nodulo-pulmonar', URL)]:
    s = s.replace(a, b)
s = re.sub(r'<meta name="keywords" content="[^"]*" />', '<meta name="keywords" content="operabilidad cáncer de pulmón, evaluación preoperatoria, función pulmonar, VEF1, DLCO, prueba de esfuerzo cardiopulmonar" />', s)
s = s.replace('"name": "Nódulos pulmonares: qué son y qué hacer"', f'"name": "{H1}"')
s = re.sub(r'"lastReviewed": "[^"]*"', f'"lastReviewed": "{FECHA}"', s, count=1)
s = re.sub(r'"dateModified": "[^"]*"', f'"dateModified": "{FECHA}"', s, count=1)
s = s.replace('<li><a href="/nodulo-pulmonar" class="active">', '<li><a href="/nodulo-pulmonar">')
# cuerpo
i, j = s.index('<main id="main-content">'), s.index('</main>') + len('</main>\n')
s = s[:i] + BODY + s[j:]
# FAQ visible
faq_html = '\n'.join(f'    <details><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q, a in FAQ)
s = re.sub(r'<h2 class="h2">Preguntas frecuentes sobre el nódulo pulmonar</h2>\s*<div class="faq">.*?</div>\n</div></section>',
           '<h2 class="h2">Preguntas frecuentes sobre la operabilidad</h2>\n  <div class="faq">\n' + faq_html + '\n  </div>\n</div></section>', s, flags=re.S)
faq_ld = {"@context": "https://schema.org", "@type": "FAQPage", "@id": URL + '#faq', "isPartOf": {"@id": URL + '#webpage'}, "inLanguage": "es",
          "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}
s = re.sub(r'<script type="application/ld\+json">\s*\{\s*"@context": "https://schema.org",\s*"@type": "FAQPage".*?</script>',
           '<script type="application/ld+json">\n' + json.dumps(faq_ld, ensure_ascii=False, indent=2) + '\n  </script>', s, flags=re.S)
s = re.sub(r'\n?<!-- firma-rev -->.*?<!-- /firma-rev -->\n?', '\n', s, flags=re.S)
assert 'nodulo-pulmonar#' not in s and 'Fleischner' not in s.split('<main')[1].split('</main>')[0]
(D / 'me-pueden-operar.html').write_text(s, encoding='utf-8')
print('✓', D / 'me-pueden-operar.html', len(TITLE), len(DESC))
