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
DESC = 'Operabilidad en cáncer de pulmón: estadio, VEF1 y DLCO postoperatorios predichos (fórmula), test cardiopulmonar, riesgo cardíaco y alternativas a la cirugía.'
FECHA = '2026-12-18'

def ref(n): return f'<sup class="ref"><a href="#ref-{n}">{n}</a></sup>'

FAQ = [
 ('¿Soy demasiado mayor para operarme?',
  'La edad por sí sola no es criterio de selección para cirugía. En mayores de 70 y de 80 años se aplica el mismo algoritmo de evaluación cardiopulmonar; el riesgo depende más de las comorbilidades que de la edad.'),
 ('Tengo enfisema o EPOC, ¿me pueden operar?',
  'Depende del VEF1 y la DLCO postoperatorios predichos y, si son límite, de la prueba de ejercicio. En tumores pequeños, una resección sublobar puede preservar parénquima.'),
 ('¿Qué exámenes me van a pedir antes de la cirugía?',
  'Estadificación: TAC, PET-CT y, ante ganglios mediastínicos sospechosos, EBUS. Operabilidad: espirometría con DLCO, estratificación del riesgo cardiovascular y, según los valores predichos, test de marcha de 6 minutos o test cardiopulmonar.'),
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

<section class="section" style="padding-top:72px;padding-bottom:16px"><div class="wrap">
  <h2 class="h2">Resecabilidad y operabilidad</h2>
  <div class="grid">
    <div class="outline">
      <div class="box-title">1. ¿El tumor se puede operar?</div>
      <p>Resecabilidad: depende del estadio TNM (tamaño y extensión del tumor, compromiso ganglionar y metástasis). Se define con TAC, PET-CT y, ante ganglios mediastínicos sospechosos, EBUS.</p>
    </div>
    <div class="outline alt">
      <div class="box-title">2. ¿El paciente tolera la cirugía?</div>
      <p>Operabilidad: depende de la función pulmonar postoperatoria predicha, del riesgo cardiovascular y de las comorbilidades.</p>
    </div>
  </div>
  <p class="after">Un tumor resecable en un paciente sin reserva funcional suficiente, o un paciente apto con un tumor irresecable, se orienta a otro tratamiento. La decisión se toma con el estudio completo, en comité multidisciplinario.</p>
</div></section>

<section class="section" style="padding-top:72px;padding-bottom:16px"><div class="wrap">
  <h2 class="h2">El estadio: ¿el tumor se puede operar?</h2>
  <ul class="list">
    <li><strong>Estadios I y II:</strong> la resección anatómica con linfadenectomía es el tratamiento de elección en el paciente operable.</li>
    <li><strong>Estadio III:</strong> indicación individualizada, a menudo con tratamiento sistémico de inducción.</li>
    <li><strong>Estadio IV:</strong> en general, tratamiento sistémico.</li>
  </ul>
  <p class="after">La estadificación mediastínica se completa antes de la cirugía. Detalle en <a href="/etapificacion">etapificación</a>, <a href="/tratamiento#cirugia">tratamiento según estadio</a> y <a href="https://broncoscopia.cl/ebus">EBUS</a>.</p>
</div></section>

<section class="section" style="padding-top:72px;padding-bottom:16px"><div class="wrap">
  <h2 class="h2">Función pulmonar: VEF1 y DLCO postoperatorios predichos</h2>
  <p class="lead">La evaluación funcional parte con la espirometría (VEF1) y la capacidad de difusión de monóxido de carbono (DLCO), expresadas en porcentaje del valor teórico. A partir de ellas se estima la función que quedará tras la resección (valores postoperatorios predichos, «ppo»).{ref(1)}</p>
  <div class="outline">
    <div class="box-title">Método anatómico (conteo de segmentos)</div>
    <p><strong>VEF1 ppo = VEF1 preoperatorio × (1 − y/z)</strong></p>
    <p><em>y</em> = segmentos funcionales (no obstruidos) que se resecan · <em>z</em> = total de segmentos funcionales.</p>
    <p>Ambos pulmones suman 19 segmentos: 10 en el derecho (superior 3, medio 2, inferior 5) y 9 en el izquierdo (superior 5, inferior 4).{ref(1)}</p>
  </div>
<figure class="seg-fig" style="margin:22px 0 8px">
<svg viewBox="0 0 810 440" role="img" aria-labelledby="seg-t seg-d" style="width:100%;height:auto;max-width:760px;display:block;margin:0 auto">
<title id="seg-t">Esquema de los 19 segmentos pulmonares por lóbulo</title>
<desc id="seg-d">Pulmón derecho con 10 segmentos: lóbulo superior 3, medio 2 e inferior 5. Pulmón izquierdo con 9: lóbulo superior 5, incluida la língula con 2, e inferior 4. Destacado el lóbulo superior derecho, 3 segmentos, como ejemplo de lobectomía.</desc>
<defs>
<clipPath id="pd"><path d="M170 40C120 40 70 120 55 220C45 300 45 360 60 395C120 380 200 385 255 395C262 330 258 250 245 180C235 110 210 40 170 40Z"/></clipPath>
<clipPath id="pi"><path d="M395 40C445 40 495 120 510 220C520 300 520 360 505 395C445 380 365 385 310 395C330 360 370 340 368 300C366 262 332 252 322 222C330 110 355 40 395 40Z"/></clipPath>
</defs>
<g transform="translate(108,0)" font-family="DM Sans,system-ui,sans-serif">
<path d="M276 0V30M289 0V30" stroke="#CFCDF0" stroke-width="3"/>
<path d="M276 30Q272 60 230 95M289 30Q293 60 335 95" fill="none" stroke="#CFCDF0" stroke-width="3"/>
<g clip-path="url(#pd)">
<polygon points="0,0 300,0 300,250 120,298 0,178" fill="#FFE3D9"/>
<polygon points="120,298 300,250 300,478" fill="#F2F1FB"/>
<polygon points="0,178 120,298 300,478 0,480" fill="#E4E2F6"/>
<path d="M0 178L300 478M120 298L300 250" stroke="#2B2A6B" stroke-width="2.5" fill="none"/>
</g>
<path d="M170 40C120 40 70 120 55 220C45 300 45 360 60 395C120 380 200 385 255 395C262 330 258 250 245 180C235 110 210 40 170 40Z" fill="none" stroke="#2B2A6B" stroke-width="2.5"/>
<g clip-path="url(#pi)">
<polygon points="265,0 565,0 565,203 265,471" fill="#F2F1FB"/>
<polygon points="565,203 565,480 265,480 265,471" fill="#E4E2F6"/>
<path d="M565 203L265 471" stroke="#2B2A6B" stroke-width="2.5"/>
<path d="M300 232L470 288" stroke="#2B2A6B" stroke-width="1.6" stroke-dasharray="6 5"/>
</g>
<path d="M395 40C445 40 495 120 510 220C520 300 520 360 505 395C445 380 365 385 310 395C330 360 370 340 368 300C366 262 332 252 322 222C330 110 355 40 395 40Z" fill="none" stroke="#2B2A6B" stroke-width="2.5"/>
<g font-size="14" font-weight="700" text-anchor="middle" fill="#1A1950">
<g fill="#fff" stroke="#B23A22" stroke-width="2"><circle cx="160" cy="100" r="14"/><circle cx="118" cy="168" r="14"/><circle cx="198" cy="160" r="14"/></g>
<g fill="#fff" stroke="#2B2A6B" stroke-width="2">
<circle cx="200" cy="305" r="14"/><circle cx="228" cy="350" r="14"/>
<circle cx="66" cy="292" r="13"/><circle cx="102" cy="318" r="13"/><circle cx="66" cy="348" r="13"/><circle cx="106" cy="365" r="13"/><circle cx="146" cy="372" r="13"/>
<circle cx="400" cy="100" r="14"/><circle cx="448" cy="160" r="14"/><circle cx="378" cy="180" r="14"/>
<circle cx="392" cy="302" r="14"/><circle cx="428" cy="298" r="14"/>
<circle cx="490" cy="318" r="14"/><circle cx="455" cy="345" r="15"/><circle cx="498" cy="362" r="13"/><circle cx="425" cy="372" r="13"/>
</g>
<g dy=".35em">
<text x="160" y="105">1</text><text x="118" y="173">2</text><text x="198" y="165">3</text>
<text x="200" y="310">4</text><text x="228" y="355">5</text>
<text x="66" y="297">6</text><text x="102" y="323">7</text><text x="66" y="353">8</text><text x="106" y="370">9</text><text x="146" y="377" font-size="12">10</text>
<text x="400" y="105">1</text><text x="448" y="165">2</text><text x="378" y="185">3</text>
<text x="392" y="307">4</text><text x="428" y="303">5</text>
<text x="490" y="323">6</text><text x="455" y="350" font-size="10">7+8</text><text x="498" y="367">9</text><text x="425" y="377" font-size="12">10</text>
</g>
</g>
</g>
<g font-family="DM Sans,system-ui,sans-serif" font-size="15" fill="#1A1950">
<text x="258" y="430" text-anchor="middle" font-weight="700">Pulmón derecho · 10</text>
<text x="527" y="430" text-anchor="middle" font-weight="700">Pulmón izquierdo · 9</text>
<g stroke="#4D4C80" stroke-width="1" fill="none"><path d="M100 145L212 165M100 262L294 302M100 350L161 348"/><path d="M666 145L570 160M666 268L550 297M666 345L618 322"/></g>
<text x="96" y="135" text-anchor="end" font-weight="700" fill="#B23A22">Superior</text><text x="96" y="153" text-anchor="end" fill="#B23A22">3 segmentos</text>
<text x="96" y="250" text-anchor="end" font-weight="700">Medio</text><text x="96" y="268" text-anchor="end">2 segmentos</text>
<text x="96" y="340" text-anchor="end" font-weight="700">Inferior</text><text x="96" y="358" text-anchor="end">5 segmentos</text>
<text x="670" y="135" font-weight="700">Superior</text><text x="670" y="153">5 segmentos</text>
<text x="670" y="257" font-weight="700">Língula</text><text x="670" y="275">segmentos 4 y 5</text>
<text x="670" y="340" font-weight="700">Inferior</text><text x="670" y="358">4 segmentos</text>
</g>
</svg>
<figcaption class="note" style="text-align:center">Esquema de los 19 segmentos según la convención de la guía ACCP; no reproduce la forma real de cada segmento. Numeración de los segmentos de cada lóbulo; en el lóbulo inferior izquierdo, el segmento basal anteromedial (7+8) se cuenta como uno. En rojo, el lóbulo superior derecho como ejemplo.</figcaption>
</figure>
  <div class="outline" style="margin-top:18px">
    <div class="box-title">Ejemplo: lobectomía superior derecha</div>
    <p>Datos: VEF1 preoperatorio = 70 % del teórico · segmentos resecados (no obstruidos) <em>y</em> = 3 · total de segmentos funcionales <em>z</em> = 19</p>
    <table style="font-size:17px;line-height:1.9;margin-top:8px;border-collapse:collapse">
      <tr><td style="padding-right:10px;white-space:nowrap">VEF1 ppo</td><td style="padding-right:10px">=</td><td style="white-space:nowrap">VEF1 preop × (1 − <em>y</em>/<em>z</em>)</td></tr>
      <tr><td style="padding-right:10px;white-space:nowrap"></td><td style="padding-right:10px">=</td><td style="white-space:nowrap">70 % × (1 − 3/19)</td></tr>
      <tr><td style="padding-right:10px;white-space:nowrap"></td><td style="padding-right:10px">=</td><td style="white-space:nowrap">70 % × 16/19</td></tr>
      <tr><td style="padding-right:10px;white-space:nowrap"></td><td style="padding-right:10px">=</td><td style="white-space:nowrap">70 % × 0,842</td></tr>
      <tr><td style="padding-right:10px;white-space:nowrap"></td><td style="padding-right:10px">≈</td><td style="white-space:nowrap"><strong>59 %</strong></td></tr>
    </table>
  </div>
  <p class="after">La DLCO ppo se calcula con las mismas fórmulas.{ref(1)}</p>
</div></section>

<section class="section" style="padding-top:72px;padding-bottom:16px"><div class="wrap">
  <h2 class="h2">Estratificación del riesgo</h2>
  <div class="grid">
    <div class="outline">
      <div class="box-title">VEF1 ppo y DLCO ppo &gt; 60 %</div>
      <p>Riesgo bajo para resección anatómica. No requiere más estudio funcional.{ref(1)}</p>
    </div>
    <div class="outline">
      <div class="box-title">VEF1 ppo y/o DLCO ppo entre 30 % y 60 %</div>
      <p>Prueba de ejercicio de baja complejidad como tamizaje: <strong>test de marcha de 6 minutos</strong>.</p>
    </div>
    <div class="outline alt">
      <div class="box-title">VEF1 ppo y/o DLCO ppo &lt; 30 %, o tamizaje no satisfactorio</div>
      <p><strong>Test cardiopulmonar</strong> con consumo máximo de oxígeno (VO2 máx). VO2 máx &gt; 20 mL/kg/min o &gt; 75 % del teórico: riesgo bajo. VO2 máx &lt; 10 mL/kg/min o &lt; 35 % del teórico: riesgo alto de mortalidad y discapacidad a largo plazo tras una resección anatómica mayor.{ref(1)}</p>
    </div>
  </div>
  <p class="after">Con función límite, en tumores pequeños puede plantearse una resección sublobar (<a href="/tratamiento#cirugia">segmentectomía o cuña</a>) para preservar parénquima.</p>
  <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:14px;max-width:720px;margin:18px auto 0">
    <a href="https://rats.cl/resecciones/cuna" style="text-decoration:none;text-align:center;display:block"><img src="/imgs/reseccion-cuna.webp" alt="Ilustración 3D del pulmón derecho: resección en cuña" width="748" height="1100" loading="lazy" style="height:260px;width:100%;object-fit:contain;margin:0 auto"><strong style="display:block;margin-top:8px;font-size:15px">Resección en cuña</strong></a>
    <a href="https://rats.cl/resecciones/segmentectomia" style="text-decoration:none;text-align:center;display:block"><img src="/imgs/reseccion-segmentectomia.webp" alt="Ilustración 3D del pulmón derecho: segmentectomía" width="703" height="1100" loading="lazy" style="height:260px;width:100%;object-fit:contain;margin:0 auto"><strong style="display:block;margin-top:8px;font-size:15px">Segmentectomía</strong></a>
    <a href="https://rats.cl/resecciones/lobectomia" style="text-decoration:none;text-align:center;display:block"><img src="/imgs/reseccion-lobectomia.webp" alt="Ilustración 3D del pulmón derecho: lobectomía" width="635" height="1100" loading="lazy" style="height:260px;width:100%;object-fit:contain;margin:0 auto"><strong style="display:block;margin-top:8px;font-size:15px">Lobectomía</strong></a>
  </div>
</div></section>

<section class="section" style="padding-top:72px;padding-bottom:16px"><div class="wrap">
  <h2 class="h2">Riesgo cardiovascular</h2>
  <p class="lead">La evaluación cardiológica precede a la funcional. Se usa el índice de riesgo cardíaco revisado recalibrado para cirugía torácica (ThRCRI).{ref(3)}</p>
  <div class="outline" style="margin-top:18px">
    <div class="box-title">ThRCRI = suma de los puntos presentes</div>
    <table style="font-size:16px;line-height:1.8;margin-top:8px;border-collapse:collapse">
      <tr><td style="padding-right:18px">Cardiopatía isquémica previa</td><td style="text-align:right;white-space:nowrap"><strong>1,5</strong></td></tr>
      <tr><td style="padding-right:18px">Accidente cerebrovascular o crisis isquémica transitoria previos</td><td style="text-align:right;white-space:nowrap"><strong>1,5</strong></td></tr>
      <tr><td style="padding-right:18px">Creatinina sérica &gt; 2 mg/dL</td><td style="text-align:right;white-space:nowrap"><strong>1</strong></td></tr>
      <tr><td style="padding-right:18px">Neumonectomía planificada</td><td style="text-align:right;white-space:nowrap"><strong>1,5</strong></td></tr>
    </table>
    <p style="margin-top:10px">Puntaje máximo: 5,5.{ref(1)}</p>
  </div>
  <p class="after">ThRCRI &gt; 1,5, cualquier cardiopatía que requiera tratamiento, una cardiopatía de sospecha reciente o la incapacidad de subir dos pisos de escaleras: evaluación cardiológica antes de la cirugía. En los demás casos se continúa con el estudio funcional.{ref(1)}</p>
</div></section>

<section class="section" style="padding-top:72px;padding-bottom:16px"><div class="wrap">
  <h2 class="h2">Algoritmo de evaluación</h2>
  <figure style="margin:8px 0 0">
    <div style="overflow-x:auto"><svg viewBox="0 0 760 700" role="img" aria-labelledby="alg-t alg-d" style="width:100%;min-width:620px;height:auto;max-width:760px;display:block;margin:0 auto" font-family="DM Sans,system-ui,sans-serif"><title id="alg-t">Algoritmo de evaluación preoperatoria en resección pulmonar</title><desc id="alg-d">Primero riesgo cardiovascular con ThRCRI; si es mayor de 1,5 o hay cardiopatía, evaluación cardiológica. Luego VEF1 y DLCO postoperatorios predichos: ambos sobre 60 % riesgo bajo; alguno entre 30 y 60 % test de marcha de 6 minutos; alguno bajo 30 % o test no satisfactorio, test cardiopulmonar. VO2 máx sobre 20 mL/kg/min o 75 % riesgo bajo; bajo 10 mL/kg/min o 35 % riesgo alto; valores intermedios riesgo moderado.</desc><defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#2B2A6B"/></marker></defs><rect x="230" y="10" width="300" height="64" rx="14" fill="#F2F1FB" stroke="#2B2A6B" stroke-width="2"/><text x="380.0" y="37.0" text-anchor="middle" font-size="15" font-weight="700" fill="#1A1950">1. Riesgo cardiovascular</text><text x="380.0" y="57.0" text-anchor="middle" font-size="15" fill="#1A1950">ThRCRI</text><rect x="570" y="10" width="180" height="64" rx="14" fill="#fff" stroke="#2B2A6B" stroke-width="2"/><text x="660.0" y="37.0" text-anchor="middle" font-size="15" fill="#1A1950">Evaluación</text><text x="660.0" y="57.0" text-anchor="middle" font-size="15" fill="#1A1950">cardiológica</text><path d="M530 42H566" fill="none" stroke="#2B2A6B" stroke-width="2" marker-end="url(#ah)"/><text x="548" y="32" text-anchor="middle" font-size="13" fill="#4D4C80" font-style="italic"></text><text x="650" y="92" text-anchor="middle" font-size="12" fill="#4D4C80" font-style="italic">si ThRCRI &gt; 1,5 o cardiopatía</text><path d="M380 74V116" fill="none" stroke="#2B2A6B" stroke-width="2" marker-end="url(#ah)"/><rect x="230" y="120" width="300" height="64" rx="14" fill="#F2F1FB" stroke="#2B2A6B" stroke-width="2"/><text x="380.0" y="147.0" text-anchor="middle" font-size="15" font-weight="700" fill="#1A1950">2. Función pulmonar</text><text x="380.0" y="167.0" text-anchor="middle" font-size="15" fill="#1A1950">VEF1 ppo y DLCO ppo</text><path d="M380 184V210M110 210H650" fill="none" stroke="#2B2A6B" stroke-width="2"/><path d="M110 210V262" fill="none" stroke="#2B2A6B" stroke-width="2" marker-end="url(#ah)"/><path d="M380 210V262" fill="none" stroke="#2B2A6B" stroke-width="2" marker-end="url(#ah)"/><path d="M650 210V444H534" fill="none" stroke="#2B2A6B" stroke-width="2" marker-end="url(#ah)"/><text x="118" y="240" text-anchor="start" font-size="13" fill="#4D4C80" font-style="italic">ambos &gt; 60 %</text><text x="388" y="240" text-anchor="start" font-size="13" fill="#4D4C80" font-style="italic">alguno 30–60 %</text><text x="642" y="240" text-anchor="end" font-size="13" fill="#4D4C80" font-style="italic">alguno &lt; 30 %</text><rect x="20" y="266" width="180" height="64" rx="14" fill="#DDF0E4" stroke="#2E7D4F" stroke-width="2"/><text x="110.0" y="293.0" text-anchor="middle" font-size="15" font-weight="700" fill="#1A1950">Riesgo bajo</text><text x="110.0" y="313.0" text-anchor="middle" font-size="15" fill="#1A1950">resección planificada</text><rect x="300" y="266" width="180" height="64" rx="14" fill="#F2F1FB" stroke="#2B2A6B" stroke-width="2"/><text x="390.0" y="293.0" text-anchor="middle" font-size="15" font-weight="700" fill="#1A1950">Test de marcha</text><text x="390.0" y="313.0" text-anchor="middle" font-size="15" fill="#1A1950">de 6 minutos</text><path d="M300 298H204" fill="none" stroke="#2B2A6B" stroke-width="2" marker-end="url(#ah)"/><text x="252" y="288" text-anchor="middle" font-size="12" fill="#4D4C80" font-style="italic">satisfactorio</text><path d="M390 330V412" fill="none" stroke="#2B2A6B" stroke-width="2" marker-end="url(#ah)"/><text x="398" y="376" text-anchor="start" font-size="13" fill="#4D4C80" font-style="italic">no satisfactorio</text><rect x="230" y="416" width="300" height="64" rx="14" fill="#F2F1FB" stroke="#2B2A6B" stroke-width="2"/><text x="380.0" y="443.0" text-anchor="middle" font-size="15" font-weight="700" fill="#1A1950">3. Test cardiopulmonar</text><text x="380.0" y="463.0" text-anchor="middle" font-size="15" fill="#1A1950">(VO2 máx)</text><path d="M380 480V510M120 510H640" fill="none" stroke="#2B2A6B" stroke-width="2"/><path d="M120 510V556" fill="none" stroke="#2B2A6B" stroke-width="2" marker-end="url(#ah)"/><path d="M380 510V556" fill="none" stroke="#2B2A6B" stroke-width="2" marker-end="url(#ah)"/><path d="M640 510V556" fill="none" stroke="#2B2A6B" stroke-width="2" marker-end="url(#ah)"/><rect x="20" y="560" width="200" height="86" rx="14" fill="#DDF0E4" stroke="#2E7D4F" stroke-width="2"/><text x="120.0" y="588.0" text-anchor="middle" font-size="15" font-weight="700" fill="#1A1950">Riesgo bajo</text><text x="120.0" y="608.0" text-anchor="middle" font-size="15" fill="#1A1950">&gt; 20 mL/kg/min</text><text x="120.0" y="628.0" text-anchor="middle" font-size="15" fill="#1A1950">o &gt; 75 % del teórico</text><rect x="280" y="560" width="200" height="86" rx="14" fill="#FFF1D6" stroke="#B7791F" stroke-width="2"/><text x="380.0" y="588.0" text-anchor="middle" font-size="14" font-weight="700" fill="#1A1950">Riesgo moderado</text><text x="380.0" y="608.0" text-anchor="middle" font-size="14" fill="#1A1950">valores intermedios</text><text x="380.0" y="628.0" text-anchor="middle" font-size="14" fill="#1A1950">decisión individual</text><rect x="540" y="560" width="200" height="86" rx="14" fill="#FFE3D9" stroke="#B23A22" stroke-width="2"/><text x="640.0" y="588.0" text-anchor="middle" font-size="15" font-weight="700" fill="#1A1950">Riesgo alto</text><text x="640.0" y="608.0" text-anchor="middle" font-size="15" fill="#1A1950">&lt; 10 mL/kg/min</text><text x="640.0" y="628.0" text-anchor="middle" font-size="15" fill="#1A1950">o &lt; 35 % del teórico</text><text x="380" y="684" text-anchor="middle" font-size="13" fill="#4D4C80">En riesgo alto se plantean resecciones menores, cirugía mínimamente invasiva o tratamiento no quirúrgico.</text></svg></div>
    <figcaption class="note" style="text-align:center">Adaptado del algoritmo de la guía ACCP 2013, que propone como prueba de baja complejidad la subida de escaleras o el <em>shuttle walk test</em>.{ref(1)}</figcaption>
  </figure>
</div></section>

<section class="section" style="padding-top:72px;padding-bottom:16px"><div class="wrap">
  <h2 class="h2">Edad y optimización preoperatoria</h2>
  <p class="lead">La edad por sí sola no es criterio de selección para cirugía. En mayores de 70 y de 80 años, la reserva cardiopulmonar se evalúa con el mismo algoritmo; el mayor riesgo observado se explica más por las comorbilidades que por la edad.{ref(2)}</p>
  <ul class="list">
    <li><strong>Cese del tabaquismo:</strong> idealmente 4 semanas antes de la cirugía.</li>
    <li><strong>Prehabilitación</strong> (entrenamiento físico y soporte nutricional), sobre todo en pacientes con función límite.</li>
  </ul>
  <p class="after">Ambas medidas forman parte de las recomendaciones de recuperación acelerada en cirugía pulmonar (ERAS/ESTS).{ref(4)}</p>
</div></section>

<section class="section" style="padding-top:72px;padding-bottom:16px"><div class="wrap">
  <h2 class="h2">Postoperatorio</h2>
  <p class="lead">Con cirugía mínimamente invasiva (<a href="https://videotoracoscopia.cl">videotoracoscopía</a> o <a href="https://rats.cl/resecciones/lobectomia">robótica</a>), la hospitalización habitual es de 3 días, el drenaje pleural se retira entre las 12 y las 24 horas y el paciente retoma su actividad a la semana.</p>
  <div style="overflow-x:auto;margin-top:20px"><svg viewBox="0 0 760 170" role="img" aria-labelledby="tl-t" style="width:100%;min-width:560px;height:auto;max-width:760px;display:block;margin:0 auto" font-family="DM Sans,system-ui,sans-serif"><title id="tl-t">Línea de tiempo del postoperatorio: cirugía, retiro del drenaje a las 12 a 24 horas, alta al tercer día y vuelta a la actividad a la semana</title><path d="M110 60H660" stroke="#CFCDF0" stroke-width="6" stroke-linecap="round"/><circle cx="110" cy="60" r="16" fill="#fff" stroke="#B23A22" stroke-width="3"/><circle cx="110" cy="60" r="6" fill="#B23A22"/><text x="110" y="28" text-anchor="middle" font-size="16" font-weight="700" fill="#B23A22">Día 0</text><text x="110" y="104" text-anchor="middle" font-size="15" font-weight="700" fill="#1A1950">Cirugía</text><text x="110" y="124" text-anchor="middle" font-size="15" fill="#1A1950">mínimamente invasiva</text><circle cx="293" cy="60" r="16" fill="#fff" stroke="#B23A22" stroke-width="3"/><circle cx="293" cy="60" r="6" fill="#B23A22"/><text x="293" y="28" text-anchor="middle" font-size="16" font-weight="700" fill="#B23A22">12–24 h</text><text x="293" y="104" text-anchor="middle" font-size="15" font-weight="700" fill="#1A1950">Retiro del</text><text x="293" y="124" text-anchor="middle" font-size="15" fill="#1A1950">drenaje pleural</text><circle cx="477" cy="60" r="16" fill="#fff" stroke="#B23A22" stroke-width="3"/><circle cx="477" cy="60" r="6" fill="#B23A22"/><text x="477" y="28" text-anchor="middle" font-size="16" font-weight="700" fill="#B23A22">Día 3</text><text x="477" y="104" text-anchor="middle" font-size="15" font-weight="700" fill="#1A1950">Alta</text><text x="477" y="124" text-anchor="middle" font-size="15" fill="#1A1950">habitual</text><circle cx="660" cy="60" r="16" fill="#fff" stroke="#B23A22" stroke-width="3"/><circle cx="660" cy="60" r="6" fill="#B23A22"/><text x="660" y="28" text-anchor="middle" font-size="16" font-weight="700" fill="#B23A22">1 semana</text><text x="660" y="104" text-anchor="middle" font-size="15" font-weight="700" fill="#1A1950">Retoma su</text><text x="660" y="124" text-anchor="middle" font-size="15" fill="#1A1950">actividad</text></svg></div>
</div></section>

<section class="section" style="padding-top:72px;padding-bottom:16px"><div class="wrap">
  <h2 class="h2">Si no me pueden operar</h2>
  <p class="lead">En el paciente médicamente inoperable con tumor periférico precoz sin compromiso ganglionar, la alternativa es la radioterapia estereotáctica corporal (SBRT).{ref(5)} En estadios más avanzados, el tratamiento es sistémico o multimodal. Detalle en <a href="/tratamiento">tratamiento</a>.</p>
</div></section>

<section class="section" style="padding-top:72px;padding-bottom:16px" id="referencias"><div class="wrap">
  <h2 class="h2">Referencias</h2>
<ol class="refs">
''' + ''.join(f'    <li id="ref-{i}">{r}</li>\n' for i, r in enumerate(REFS, 1)) + '''  </ol>
</div></section>

<section class="section" style="padding-top:72px;padding-bottom:16px"><div class="wrap">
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
s = re.sub(r'<meta name="keywords" content="[^"]*" />', '<meta name="keywords" content="operabilidad cáncer de pulmón, evaluación preoperatoria, función pulmonar, VEF1, DLCO, test cardiopulmonar" />', s)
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

# Desplegable de Tratamiento en el menú (la plantilla puede venir sin él)
import subprocess, pathlib
subprocess.run(["python3", str(pathlib.Path(__file__).resolve().parents[2] / "scripts" / "menucp.py")], check=True)
