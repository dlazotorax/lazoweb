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
DESC = 'Cómo se decide si un cáncer de pulmón se puede operar: estadio, función pulmonar, corazón y estado general. Qué exámenes se piden y qué pasa si no se opera.'
FECHA = '2026-12-18'

def ref(n): return f'<sup class="ref"><a href="#ref-{n}">{n}</a></sup>'

FAQ = [
 ('¿Soy demasiado mayor para operarme?',
  'La edad por sí sola no es un criterio para descartar la cirugía. A los pacientes mayores de 70 u 80 años se les hace la misma evaluación de función pulmonar y del corazón que a cualquier otro. Lo que aumenta el riesgo son las enfermedades asociadas, más que la edad.'),
 ('Tengo enfisema o EPOC, ¿me pueden operar?',
  'Depende de cuánta función pulmonar quedará después de la cirugía. Se calcula con la espirometría y la difusión de monóxido de carbono, y según el resultado se completa con una prueba de ejercicio. En algunos tumores pequeños se puede sacar menos pulmón para conservar función.'),
 ('¿Qué exámenes me van a pedir antes de la cirugía?',
  'Para el estadio: TAC, PET-CT y, cuando hay ganglios sospechosos, EBUS. Para saber si tolera la cirugía: espirometría con difusión de monóxido de carbono, evaluación del riesgo cardíaco y, según los resultados, el test de marcha de 6 minutos o la prueba de esfuerzo cardiopulmonar.'),
 ('Si no me pueden operar, ¿qué alternativas hay?',
  'En tumores pequeños sin ganglios comprometidos, la alternativa es la radioterapia estereotáctica (SBRT). En estadios más avanzados, el tratamiento es sistémico o combinado, según el caso.'),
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
    <p>Que un cáncer de pulmón se pueda operar depende de dos preguntas distintas: si el tumor se puede sacar completo y si el paciente tolera la cirugía. Se responden por separado, con exámenes distintos.</p>
  </div>
</div>

<section class="section"><div class="wrap">
  <h2 class="h2">Dos preguntas, no una</h2>
  <div class="grid">
    <div class="outline">
      <div class="box-title">1. ¿El tumor se puede sacar?</div>
      <p>Depende del estadio: tamaño del tumor, compromiso de los ganglios y presencia de metástasis. Se define con TAC, PET-CT y, cuando hay ganglios sospechosos, EBUS.</p>
    </div>
    <div class="outline alt">
      <div class="box-title">2. ¿El paciente tolera la cirugía?</div>
      <p>Depende de cuánto pulmón quedará después de la operación, del corazón y del estado general. Se evalúa con pruebas de función pulmonar, riesgo cardíaco y, según el caso, pruebas de ejercicio.</p>
    </div>
  </div>
  <p class="after">Si el tumor se puede sacar pero el paciente no tolera la cirugía, o al revés, se indica otro tratamiento. Por eso la decisión se toma con el estudio completo, en comité multidisciplinario.</p>
</div></section>

<section class="section"><div class="wrap">
  <h2 class="h2">El estadio: ¿el tumor se puede sacar?</h2>
  <ul class="list">
    <li><strong>Estadios I y II:</strong> la cirugía es el tratamiento de elección cuando el paciente la tolera.</li>
    <li><strong>Estadio III:</strong> la decisión es caso a caso, a menudo con tratamiento antes de la cirugía.</li>
    <li><strong>Estadio IV:</strong> por lo general el tratamiento es sistémico.</li>
  </ul>
  <p class="after">Antes de operar se confirma el estado de los ganglios del mediastino. Detalle en <a href="/etapificacion">etapificación</a>, <a href="/tratamiento#cirugia">tratamiento según estadio</a> y <a href="https://broncoscopia.cl/ebus">EBUS</a>.</p>
</div></section>

<section class="section"><div class="wrap">
  <h2 class="h2">La función pulmonar: ¿cuánto pulmón quedará?</h2>
  <p class="lead">La evaluación parte con dos exámenes: la <strong>espirometría</strong>, que mide el aire que se bota en el primer segundo (VEF1), y la <strong>difusión de monóxido de carbono</strong> (DLCO), que mide qué tan bien pasa el oxígeno del pulmón a la sangre. Con esos valores y la cantidad de pulmón que se va a sacar se calcula la función que quedará después de la cirugía (valores «posoperatorios predichos»).{ref(1)}</p>
  <div class="grid">
    <div class="outline">
      <div class="box-title">Más de 60 % en ambos</div>
      <p>Riesgo bajo. No se necesitan más exámenes.{ref(1)}</p>
    </div>
    <div class="outline">
      <div class="box-title">Entre 30 % y 60 %</div>
      <p>Se agrega una prueba de ejercicio simple. En la práctica del Dr. David Lazo Pérez es el <strong>test de marcha de 6 minutos</strong>.</p>
    </div>
    <div class="outline alt">
      <div class="box-title">Menos de 30 %</div>
      <p>Se indica la <strong>prueba de esfuerzo cardiopulmonar</strong>, que mide el consumo máximo de oxígeno. Sobre 20 mL/kg/min el riesgo es bajo; bajo 10 mL/kg/min, alto para una resección anatómica mayor.{ref(1)}</p>
    </div>
  </div>
  <p class="after">La prueba de esfuerzo cardiopulmonar también se indica cuando la prueba simple no es satisfactoria.{ref(1)} Cuando la función es límite, en tumores pequeños a veces se puede sacar menos pulmón, con una <a href="/tratamiento#cirugia">segmentectomía o una cuña</a>.</p>
</div></section>

<section class="section"><div class="wrap">
  <h2 class="h2">El corazón</h2>
  <p class="lead">La evaluación del corazón va primero. Se usa un puntaje adaptado a la cirugía de pulmón (índice de riesgo cardíaco recalibrado) que considera enfermedad cerebrovascular, enfermedad coronaria, enfermedad renal y si se hará una neumonectomía. Con un puntaje bajo se sigue con la evaluación pulmonar; con uno alto, se pide evaluación cardiológica antes.{ref(3)}</p>
</div></section>

<section class="section"><div class="wrap">
  <h2 class="h2">La edad y el estado general</h2>
  <p class="lead">La edad por sí sola no es un criterio para descartar la cirugía. A los mayores de 70 y de 80 años se les hace la misma evaluación que a cualquier paciente; el mayor riesgo se explica más por las enfermedades asociadas que por la edad.{ref(2)}</p>
  <ul class="list">
    <li><strong>Dejar de fumar:</strong> idealmente 4 semanas antes de la cirugía.</li>
    <li><strong>Prehabilitación</strong> (ejercicio y nutrición), sobre todo en pacientes con función pulmonar límite.</li>
  </ul>
  <p class="after">Ambas medidas forman parte de las recomendaciones de recuperación acelerada después de la cirugía de pulmón.{ref(4)}</p>
</div></section>

<section class="section"><div class="wrap">
  <h2 class="h2">Después de la cirugía</h2>
  <p class="lead">Con cirugía mínimamente invasiva (<a href="https://videotoracoscopia.cl">videotoracoscopía</a> o <a href="https://rats.cl/resecciones/lobectomia">robótica</a>), la hospitalización habitual es de 3 días, el drenaje se retira entre las 12 y las 24 horas, y el paciente vuelve a su actividad a la semana.</p>
</div></section>

<section class="section"><div class="wrap">
  <h2 class="h2">Si no me pueden operar</h2>
  <p class="lead">En tumores pequeños sin ganglios comprometidos, la alternativa a la cirugía es la radioterapia estereotáctica (SBRT).{ref(5)} En estadios más avanzados, el tratamiento es sistémico o combinado. Detalle en <a href="/tratamiento">tratamiento</a>.</p>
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
