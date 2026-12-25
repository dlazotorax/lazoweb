#!/usr/bin/env python3
"""Genera el contenido de /cirugia-hiperhidrosis/, /hiperhidrosis-palmar/ y /hiperhidrosis-axilar/.

Reescribe título, descripción, cabecera, texto y JSON-LD de la página de cirugía, y usa ese
mismo HTML como plantilla para las páginas palmar y axilar. Se puede correr varias veces.
Después: firma, entidad, youtube, wikidata, medidas, lastmod y audit (scripts/).

Las FAQ se escriben una sola vez aquí: de la misma lista salen el acordeón y el JSON-LD.
"""
import html
import json
import re
from pathlib import Path

SITIO = Path(__file__).resolve().parents[2] / "dist" / "hiperhidrosis"
BASE = "https://hiperhidrosis.cl"
REVISION = "2026-12-25"  # fecha de aprobación de David


def esquema(zonas):
    """Cadena simpática y costillas 2.ª a 5.ª; zonas: lista de (nombre, detalle, y1, y2)."""
    y = {2: 60, 3: 125, 4: 190, 5: 255}
    s = ['<svg viewBox="0 0 420 310" role="img" aria-labelledby="esq-t" xmlns="http://www.w3.org/2000/svg">',
         '<title id="esq-t">Esquema de la cadena simpática torácica sobre las costillas 2.ª a 5.ª y altura de la sección según la zona</title>']
    for n, yy in y.items():
        s.append(f'<path d="M52 {yy}C100 {yy-14} 150 {yy-8} 196 {yy+12}" fill="none" stroke="#D5DEE9" stroke-width="15" stroke-linecap="round"/>')
        s.append(f'<text x="8" y="{yy+6}" font-size="17" font-weight="600" fill="#5E6B86">{n}.ª</text>')
    s.append('<path d="M92 14V296" stroke="#2C8C9E" stroke-width="5" stroke-linecap="round"/>')
    for yy in (88, 153, 218, 283):
        s.append(f'<ellipse cx="92" cy="{yy}" rx="8" ry="12" fill="#2C8C9E"/>')
    for i, (nombre, detalle, a, b) in enumerate(zonas):
        x = 222
        ya, yb = y[a], y[b]
        if a != b and len(zonas) > 1:
            ya, yb = (ya, yb - 10) if i == 0 else (ya + 14, yb)
        m = (ya + yb) / 2
        marca = f"M{x} {ya}H{x+14}" if a == b else f"M{x} {ya}H{x+14}V{yb}H{x}"
        s.append(f'<path d="{marca}" fill="none" stroke="#15224A" stroke-width="2.5"/>')
        s.append(f'<text x="{x+26}" y="{m-2:g}" font-size="19" font-weight="700" fill="#15224A">{nombre}</text>')
        s.append(f'<text x="{x+26}" y="{m+20:g}" font-size="16" fill="#44516E">{detalle}</text>')
    for n in sorted({n for z in zonas for n in z[2:]}):
        s.append(f'<path d="M78 {y[n]-7}H106" stroke="#15224A" stroke-width="5" stroke-linecap="round"/>')
    return "".join(s) + "</svg>"


CERFOLIO = ('Cerfolio RJ, De Campos JR, Bryant AS, et al. The Society of Thoracic Surgeons expert consensus for the '
            'surgical treatment of hyperhidrosis. Ann Thorac Surg. 2011;91(5):1642-8.', '10.1016/j.athoracsur.2011.01.105')
MUNIA = ('Munia MA, Wolosker N, Kaufmann P, et al. Sustained benefit lasting one year from T4 instead of T3-T4 '
         'sympathectomy for isolated axillary hyperhidrosis. Clinics (Sao Paulo). 2008;63(6):771-4.', '10.1590/s1807-59322008000600011')

CIRUGIA = {
    "ruta": "cirugia-hiperhidrosis",
    "titulo": "Simpatectomía por hiperhidrosis · Dr. David Lazo Pérez",
    "nombre": "Simpatectomía por hiperhidrosis",
    "desc": "Simpatectomía ambulatoria: 2 incisiones, de 3 y 5 mm, menos de una hora y alta el mismo día. Candidatos, técnica y resultados. Dr. David Lazo Pérez.",
    "imagen": "cadena-simpatica-toracica.jpg",
    "foto": ("cirugia-videotoracoscopia.jpg", 1200, 611),
    "alt": "Ilustración de una cirugía por videotoracoscopía",
    "lede": 'La simpatectomía torácica por <a href="https://videotoracoscopia.cl">videotoracoscopía</a> es la cirugía de la hiperhidrosis severa de manos y axilas. Se realiza con dos incisiones, una de 3&nbsp;mm y otra de 5&nbsp;mm, dura menos de una hora y el alta es el mismo día.',
    "faq": [
        ("¿Simpatectomía y simpaticotomía son lo mismo?", "Los dos nombres se usan para la misma cirugía. En sentido estricto, la simpatectomía extirpa un segmento de la cadena simpática y la simpaticotomía solo la secciona. En ambos casos se interrumpe el estímulo nervioso hacia las glándulas sudoríparas de la zona."),
        ("¿La cirugía de hiperhidrosis es ambulatoria?", "Sí. El paciente ingresa por la mañana, se opera y vuelve a su casa el mismo día. No requiere pasar la noche hospitalizado, porque no se separan las costillas ni se abre el tórax."),
        ("¿Se operan los dos lados en la misma cirugía?", "Sí. Una vez seccionada la cadena simpática del lado derecho se realiza la del lado izquierdo, en el mismo acto quirúrgico y bajo la misma anestesia."),
        ("¿Qué anestesia se usa?", "Anestesia general. La cirugía dura menos de una hora y el paciente despierta en pabellón, ya con el efecto sobre la sudoración presente."),
        ("¿Duele mucho después?", "El dolor postoperatorio es leve y se controla con analgésicos orales. No se separan las costillas, que es lo que duele en la cirugía torácica clásica."),
        ("¿Quedan cicatrices visibles?", "Son dos incisiones a la altura de la axila, una de 3 mm y otra de 5 mm, que quedan ocultas en el pliegue axilar. No hay cicatrices en el pecho ni en la espalda."),
        ("¿La cirugía de hiperhidrosis es definitiva?", "Sí. La sección de la cadena simpática bloquea de forma permanente el estímulo nervioso hacia las glándulas sudoríparas de la zona tratada. No requiere sesiones de mantención, a diferencia de la toxina botulínica o la iontoforesis."),
        ("¿Tengo que ver primero a un dermatólogo?", "En la mayoría de los casos, sí. La hiperhidrosis leve y moderada se trata con antitranspirantes de cloruro de aluminio, iontoforesis y toxina botulínica, y eso corresponde al dermatólogo. La cirugía se plantea cuando ese tratamiento no fue suficiente. No se necesita una interconsulta formal, pero conviene llegar sabiendo qué se probó y con qué resultado."),
        ("¿Sirve para la sudoración de los pies?", "No. Para la hiperhidrosis plantar el tratamiento quirúrgico se encuentra en fase experimental y aún no está disponible en Chile. Una parte de los pacientes con hiperhidrosis palmar nota alguna mejoría plantar tras la simpatectomía, pero no es un resultado que pueda prometerse."),
        ("¿Cuántos días debo faltar al trabajo?", "La mayoría retoma su actividad habitual entre 24 y 48 horas después de la cirugía. En trabajos con esfuerzo físico importante conviene definirlo caso a caso en el control postoperatorio."),
    ],
    "refs": [CERFOLIO, MUNIA],
    "cuerpo": """
    <h2>La cirugía en resumen</h2>
    <dl class="ficha">
      <div><dt>Incisiones</dt><dd>Dos por lado, en la axila: 3&nbsp;mm y 5&nbsp;mm</dd></div>
      <div><dt>Anestesia</dt><dd>General</dd></div>
      <div><dt>Duración</dt><dd>Menos de una hora, ambos lados</dd></div>
      <div><dt>Alta</dt><dd>El mismo día</dd></div>
      <div><dt>Vida cotidiana</dt><dd>Entre 24 y 48 horas</dd></div>
    </dl>

    <h2>¿Quién es candidato a la cirugía?</h2>
    <p>La simpatectomía no es el primer paso del tratamiento. Se indica cuando la hiperhidrosis es severa, localizada y no ha respondido al tratamiento médico dirigido por un dermatólogo.</p>
    <ul>
      <li><a href="/hiperhidrosis-palmar/">Hiperhidrosis palmar</a> severa. Es la mejor indicación: el resultado es inmediato y el más predecible de todas las localizaciones.</li>
      <li><a href="/hiperhidrosis-axilar/">Hiperhidrosis axilar</a> severa que no cedió con antitranspirantes de cloruro de aluminio, iontoforesis ni toxina botulínica.</li>
      <li>Hiperhidrosis facial y rubor facial patológico, en casos seleccionados. Es la localización con mayor probabilidad de sudoración compensatoria postoperatoria, por lo que la indicación es más restrictiva.</li>
    </ul>
    <p>Si la sudoración es <a href="/hiperhidrosis-localizada-leve/">leve</a> o <a href="/hiperhidrosis-localizada-moderada/">moderada</a>, el tratamiento corresponde al dermatólogo. El <a href="/test-nivel-de-severidad/">test de severidad</a> ayuda a orientarse antes de consultar.</p>

    <h2>¿En qué consiste la simpatectomía?</h2>
    <div class="media-split media-split--img-right">
      <div class="media-split__body">
        <p>La cadena simpática es un nervio que baja por el interior del tórax, a cada lado de la columna, apoyado sobre las costillas. Lleva a las glándulas sudoríparas la orden de sudar. La cirugía consiste en seccionarla a la altura que corresponde a la zona afectada.</p>
        <p>Se realiza por videotoracoscopía con dos pequeñas incisiones a la altura de la axila, una de 3&nbsp;mm y otra de 5&nbsp;mm. Por ellas se introducen la cámara y el instrumento con el que se secciona la cadena. Terminado el lado derecho se realiza el izquierdo, en la misma cirugía.</p>
        <p>Se opera con anestesia general y en forma ambulatoria: el paciente ingresa por la mañana y vuelve a su casa el mismo día.</p>
      </div>
      <figure class="img-card media-split__media media-split__media--tall">
        <img src="/assets/cadena-simpatica-toracica.jpg" alt="Ilustración de la cadena simpática torácica y sus ganglios, junto a la columna" width="800" height="1215" loading="lazy" decoding="async">
      </figure>
    </div>

    <h2>¿A qué altura se secciona el nervio?</h2>
    <p>Depende de la zona que suda. El nivel se nombra según la costilla sobre la que se interrumpe la cadena:</p>
    <ul>
      <li>Manos: sobre la 4.ª costilla (R4).</li>
      <li>Axilas: sobre la 4.ª costilla (R4).</li>
      <li>Sudor de la cara: sobre la 3.ª costilla (R3).</li>
    </ul>
    <figure class="esquema">
      """ + esquema([("Sudor facial", "3.ª costilla (R3)", 3, 3), ("Manos y axilas", "4.ª costilla (R4)", 4, 4)]) + """
      <figcaption>Altura de la sección de la cadena simpática según la zona.</figcaption>
    </figure>
    <p>El consenso de la Society of Thoracic Surgeons sugiere R3 para el sudor de la cara. En las manos considera óptima R3 y razonable R4, y en las axilas recomienda R4 y R5<sup><a href="#ref-1">1</a></sup>. En un estudio aleatorizado con 64 pacientes con hiperhidrosis axilar, la sección solo a nivel T4 controló la sudoración en todos los casos al año de seguimiento<sup><a href="#ref-2">2</a></sup>.</p>

    <h2>Resultados</h2>
    <p>El efecto se nota al despertar de la anestesia. En general el éxito de esta operación es superior al 95%, dependiendo de la zona a tratar:</p>
    <ul>
      <li>Hiperhidrosis palmar: 99%</li>
      <li>Hiperhidrosis axilar y facial: 95-96%</li>
    </ul>

    <h2>¿Cómo es la recuperación?</h2>
    <ul>
      <li>Alta: el mismo día.</li>
      <li>Dolor: leve, controlable con analgésicos orales.</li>
      <li>Vuelta a la vida cotidiana: entre 24 y 48 horas.</li>
      <li>Cicatrices: dos incisiones en la axila, de 3&nbsp;mm y 5&nbsp;mm, que quedan ocultas en el pliegue.</li>
    </ul>

    <h2>Efectos secundarios</h2>
    <p>Su principal efecto secundario es la <a href="/2020/11/13/sudoracion-compensatoria-el-temido-efecto-secundario-de-la-simpatectomia/">sudoración compensatoria</a>: el organismo desvía el estímulo de la sudoración hacia zonas no intervenidas, como espalda, pecho, abdomen y piernas. Habitualmente disminuye con el pasar de las semanas hasta pasar desapercibida.</p>
    <p>Casi todos los pacientes presentan algún grado de sudoración compensatoria (más del 80&nbsp;% de los casos), habitualmente leve. Solo entre un 1 y un 8&nbsp;% la considera muy severa. Por este motivo la indicación quirúrgica se conversa entre cirujano y paciente antes de decidir.</p>

    <h2>Contraindicaciones</h2>
    <p>Son escasas y corresponden principalmente a pacientes con bradicardia extrema (incluye a algunos deportistas de alto rendimiento), vagotonía o disautonomía con lipotimias frecuentes.</p>
    <p>La obesidad no es una contraindicación absoluta, pero aumenta el riesgo de sudoración compensatoria. Se sugiere posponer la intervención hasta lograr la mayor corrección posible del IMC.</p>

    <h2>Riesgos y complicaciones</h2>
    <p>Las complicaciones son muy poco frecuentes, pero existen: hemorragia, infecciones, neumotórax, derrame pleural y, muy rara vez, síndrome de Horner (caída transitoria y parcial de un párpado).</p>

    <h2>¿Quién realiza la simpatectomía?</h2>
    <p>Es una operación dentro del tórax y corresponde a un cirujano torácico. El Dr. David Lazo Pérez, <a href="https://cirugiatoracica.cl/perfil">cirujano torácico</a> en Santiago, tiene más de 19 años de experiencia en simpatectomía torácica.</p>
""",
}

PALMAR = {
    "ruta": "hiperhidrosis-palmar",
    "titulo": "Hiperhidrosis palmar: cirugía · Dr. David Lazo Pérez",
    "nombre": "Hiperhidrosis palmar: sudor excesivo de manos",
    "desc": "Sudor excesivo de manos: cuándo se puede operar, cómo es la simpatectomía, resultados y recuperación. Dr. David Lazo Pérez, cirujano torácico.",
    "imagen": "sudor-palma-mano.jpg",
    "alt": "Primer plano de la palma de una mano con una gota de sudor",
    "condicion": ("Hiperhidrosis palmar", "Sudor excesivo de manos"),
    "lede": 'La sudoración excesiva de las manos se puede operar cuando es severa y no respondió al tratamiento médico. La cirugía es la <a href="/cirugia-hiperhidrosis/">simpatectomía torácica</a>, es ambulatoria y las manos quedan secas desde el momento de despertar.',
    "faq": [
        ("¿Qué especialista opera la sudoración de las manos?", "El cirujano torácico, porque el nervio que se secciona está dentro del tórax. El tratamiento previo, con antitranspirantes, iontoforesis o toxina botulínica, corresponde al dermatólogo."),
        ("¿Se operan las dos manos en la misma cirugía?", "Sí. Se secciona la cadena simpática de ambos lados del tórax en el mismo acto quirúrgico. En las manos no se hace ninguna incisión."),
        ("¿Las manos quedan demasiado secas?", "Puede ocurrir y depende de la altura de la sección. En un estudio aleatorizado con 141 pacientes, la sequedad excesiva se presentó en 12,9 % de los operados a nivel T3 y en 1,4 % de los operados a nivel T4."),
        ("¿El sudor de manos puede volver?", "Es infrecuente. En una serie de 298 pacientes con hiperhidrosis palmar controlados a 5 años, la curación fue de 99,7 %, con una recidiva."),
        ("También me sudan las axilas, ¿se puede operar todo junto?", "Sí. Se trata en la misma cirugía y con las mismas incisiones. La cadena simpática se secciona a la misma altura, sobre la 4.ª costilla."),
        ("¿Mejora también la sudoración de los pies?", "Una parte de los pacientes nota alguna mejoría, pero no es un resultado que pueda prometerse. La simpatectomía torácica no se indica para tratar los pies."),
        ("¿Cuándo puedo volver a usar las manos con normalidad?", "Desde el mismo día, porque las incisiones están en la axila. La vuelta a la vida cotidiana es entre 24 y 48 horas después de la cirugía."),
    ],
    "refs": [
        CERFOLIO,
        ("Zhang W, Wei Y, Jiang H, et al. T3 versus T4 thoracoscopic sympathectomy for palmar hyperhidrosis: a meta-analysis and systematic review. J Surg Res. 2017;218:124-131.", "10.1016/j.jss.2017.05.063"),
        ("Zhang D, Zhuang W, Lan Z, et al. Long-term follow-up in quality of life before and after endoscopic thoracic sympathicotomy in 367 patients with palmar hyperhidrosis. Ann Palliat Med. 2022;11(6):1961-1968.", "10.21037/apm-21-2860"),
        ("Liu Y, Yang J, Liu J, et al. Surgical treatment of primary palmar hyperhidrosis: a prospective randomized study comparing T3 and T4 sympathicotomy. Eur J Cardiothorac Surg. 2009;35(3):398-402.", "10.1016/j.ejcts.2008.10.048"),
        ("Hernández JM, Salinas G, Nodal J. Estandarización de una técnica en el tiempo y su impacto en los resultados para hiperhidrosis palmar primaria. Rev Cir. 2019;71(6).", "10.35687/s2452-45492019006341"),
    ],
    "cuerpo": """
    <h2>Me sudan mucho las manos, ¿me puedo operar?</h2>
    <p>La palmar es la mejor indicación de la cirugía de hiperhidrosis. Se considera cuando se cumplen estas condiciones:</p>
    <ul>
      <li>La sudoración es severa: moja el papel, dificulta escribir, usar pantallas o herramientas, o hace evitar dar la mano.</li>
      <li>Es primaria: afecta a ambas manos, suele comenzar en la infancia, desaparece durante el sueño y no se debe a otra enfermedad.</li>
      <li>El tratamiento médico no fue suficiente o no se toleró.</li>
      <li>No hay una <a href="/cirugia-hiperhidrosis/#contraindicaciones">contraindicación</a>, como la bradicardia extrema.</li>
    </ul>
    <p>El <a href="/test-nivel-de-severidad/">test de severidad</a> ayuda a orientarse antes de consultar.</p>

    <h2>¿Qué se prueba antes de operar?</h2>
    <p>El tratamiento médico lo dirige el dermatólogo y, para las manos, incluye:</p>
    <ul>
      <li><a href="/hiperhidrosis-localizada-leve/">Antitranspirantes de cloruro de aluminio</a>, en los casos leves.</li>
      <li><a href="/hiperhidrosis-localizada-moderada/">Iontoforesis</a>: corriente eléctrica de bajo voltaje, en sesiones que se repiten.</li>
      <li>Toxina botulínica: su efecto es transitorio y la inyección en las palmas es dolorosa.</li>
      <li>Medicamentos orales, con control médico.</li>
    </ul>

    <h2>¿Cómo se opera la sudoración de las manos?</h2>
    <p>La cirugía no se hace en las manos. Se secciona la cadena simpática, el nervio que les ordena sudar, dentro del tórax y por dos incisiones en cada axila, de 3&nbsp;mm y 5&nbsp;mm. Se realiza con anestesia general y dura menos de una hora.</p>
    <p>La cadena se secciona sobre la 4.ª costilla (R4). El consenso de la Society of Thoracic Surgeons considera óptima la sección sobre la 3.ª costilla (R3), porque es la que deja las manos más secas, y razonable la sección R4<sup><a href="#ref-1">1</a></sup>. Un metaanálisis de 10 estudios y 1.195 pacientes no encontró diferencias entre los niveles T3 y T4 en la resolución de los síntomas ni en la satisfacción<sup><a href="#ref-2">2</a></sup>.</p>
    <figure class="esquema">
      """ + esquema([("Manos", "4.ª costilla (R4)", 4, 4)]) + """
      <figcaption>Altura de la sección en la hiperhidrosis palmar.</figcaption>
    </figure>
    <p>El detalle de la técnica está en la página de <a href="/cirugia-hiperhidrosis/">simpatectomía por hiperhidrosis</a>.</p>

    <h2>¿Qué resultado se puede esperar?</h2>
    <p>El éxito en la hiperhidrosis palmar es de 99%. Las manos están secas y tibias al despertar de la anestesia, antes de salir de pabellón.</p>
    <p>En un seguimiento de 367 pacientes operados por hiperhidrosis palmar, con una mediana de 14 meses, el 90,7&nbsp;% refirió una mejor calidad de vida<sup><a href="#ref-3">3</a></sup>.</p>

    <h2>Recuperación y efectos secundarios</h2>
    <p>El alta es el mismo día, el dolor es leve y la vuelta a la vida cotidiana es entre 24 y 48 horas.</p>
    <p>El principal efecto secundario es la <a href="/2020/11/13/sudoracion-compensatoria-el-temido-efecto-secundario-de-la-simpatectomia/">sudoración compensatoria</a>. Se explica junto con los riesgos en la página de <a href="/cirugia-hiperhidrosis/#efectos-secundarios">simpatectomía</a> y se conversa en la consulta antes de decidir.</p>

    <h2>¿Quién opera la hiperhidrosis palmar?</h2>
    <p>El Dr. David Lazo Pérez, <a href="https://cirugiatoracica.cl/perfil">cirujano torácico</a> en Santiago, tiene más de 19 años de experiencia en simpatectomía torácica. La evaluación puede ser presencial o por telemedicina.</p>
""",
}

AXILAR = {
    "ruta": "hiperhidrosis-axilar",
    "titulo": "Hiperhidrosis axilar: cirugía · Dr. David Lazo Pérez",
    "nombre": "Hiperhidrosis axilar: sudor excesivo de axilas",
    "desc": "Sudor excesivo de axilas: qué se prueba antes, cuándo se puede operar, cómo es la simpatectomía y qué resultado esperar. Dr. David Lazo Pérez.",
    "imagen": "zona-axilar.jpg",
    "alt": "Camisa azul con una mancha de sudor en la axila",
    "condicion": ("Hiperhidrosis axilar", "Sudor excesivo de axilas"),
    "lede": 'La sudoración excesiva de las axilas se trata primero con medidas médicas. Cuando es severa y no respondió a ellas, se puede operar mediante una <a href="/cirugia-hiperhidrosis/">simpatectomía torácica</a>, que es ambulatoria.',
    "faq": [
        ("¿Qué especialista trata el sudor de las axilas?", "El dermatólogo dirige el tratamiento médico, con antitranspirantes o toxina botulínica. El cirujano torácico evalúa a quienes tienen una hiperhidrosis severa que no respondió a ese tratamiento."),
        ("¿Qué diferencia hay entre la toxina botulínica y la cirugía?", "La toxina botulínica actúa sobre las glándulas de la zona inyectada, dura de 3 a 7 meses y se debe repetir. La cirugía secciona el nervio que ordena sudar y su efecto es permanente."),
        ("También me sudan las manos, ¿se puede operar todo junto?", "Sí. Se trata en la misma cirugía y con las mismas incisiones. La cadena simpática se secciona a la misma altura, sobre la 4.ª costilla."),
        ("¿El sudor de axilas puede volver después de operar?", "Puede ocurrir. En una serie de 163 pacientes operados por distintas localizaciones, la recidiva en el grupo axilar fue de 7,4 %."),
        ("¿Se operan las dos axilas en la misma cirugía?", "Sí. Se secciona la cadena simpática de ambos lados del tórax en el mismo acto quirúrgico y bajo la misma anestesia."),
        ("¿Quedan cicatrices en la axila?", "Son dos incisiones por lado, una de 3 mm y otra de 5 mm, que quedan ocultas en el pliegue axilar."),
    ],
    "refs": [
        CERFOLIO,
        MUNIA,
        ("Jeganathan R, Jordan S, Jones M, et al. Bilateral thoracoscopic sympathectomy: results and long-term follow-up. Interact Cardiovasc Thorac Surg. 2008;7(1):67-70.", "10.1510/icvts.2007.162479"),
    ],
    "cuerpo": """
    <h2>Me sudan mucho las axilas, ¿me puedo operar?</h2>
    <p>La cirugía se considera cuando se cumplen estas condiciones:</p>
    <ul>
      <li>La sudoración es severa: moja la ropa, obliga a cambiarse durante el día o condiciona qué ropa usar.</li>
      <li>Es primaria: afecta a ambas axilas, desaparece durante el sueño y no se debe a otra enfermedad.</li>
      <li>El tratamiento médico no fue suficiente o no se toleró.</li>
      <li>No hay una <a href="/cirugia-hiperhidrosis/#contraindicaciones">contraindicación</a>, como la bradicardia extrema.</li>
    </ul>
    <p>El <a href="/test-nivel-de-severidad/">test de severidad</a> ayuda a orientarse antes de consultar.</p>

    <h2>¿Qué se prueba antes de operar?</h2>
    <p>El tratamiento médico lo dirige el dermatólogo y, para las axilas, incluye:</p>
    <ul>
      <li><a href="/hiperhidrosis-localizada-leve/">Antitranspirantes de cloruro de aluminio</a>, en los casos leves.</li>
      <li><a href="/hiperhidrosis-localizada-moderada/">Toxina botulínica</a>: su efecto dura de 3 a 7 meses y luego se debe repetir.</li>
      <li>Medicamentos orales, con control médico.</li>
    </ul>

    <h2>¿Cómo se opera la sudoración de las axilas?</h2>
    <p>La cirugía no extirpa las glándulas de la axila. Se secciona la cadena simpática, el nervio que les ordena sudar, dentro del tórax y por dos incisiones en cada axila, de 3&nbsp;mm y 5&nbsp;mm. Se realiza con anestesia general y dura menos de una hora.</p>
    <p>La cadena se secciona sobre la 4.ª costilla (R4). El consenso de la Society of Thoracic Surgeons recomienda R4 y R5, y considera R5 sola otra opción<sup><a href="#ref-1">1</a></sup>. En un estudio aleatorizado con 64 pacientes con hiperhidrosis axilar, la sección solo a nivel T4 controló la sudoración en todos los casos al año de seguimiento<sup><a href="#ref-2">2</a></sup>.</p>
    <figure class="esquema">
      """ + esquema([("Axilas", "4.ª costilla (R4)", 4, 4)]) + """
      <figcaption>Altura de la sección en la hiperhidrosis axilar.</figcaption>
    </figure>
    <p>El detalle de la técnica está en la página de <a href="/cirugia-hiperhidrosis/">simpatectomía por hiperhidrosis</a>.</p>

    <h2>¿Qué resultado se puede esperar?</h2>
    <p>El éxito en la hiperhidrosis axilar es de 95-96%. El efecto se nota al despertar de la anestesia.</p>

    <h2>Recuperación y efectos secundarios</h2>
    <p>El alta es el mismo día, el dolor es leve y la vuelta a la vida cotidiana es entre 24 y 48 horas.</p>
    <p>El principal efecto secundario es la <a href="/2020/11/13/sudoracion-compensatoria-el-temido-efecto-secundario-de-la-simpatectomia/">sudoración compensatoria</a>. Se explica junto con los riesgos en la página de <a href="/cirugia-hiperhidrosis/#efectos-secundarios">simpatectomía</a> y se conversa en la consulta antes de decidir.</p>

    <h2>¿Quién opera la hiperhidrosis axilar?</h2>
    <p>El Dr. David Lazo Pérez, <a href="https://cirugiatoracica.cl/perfil">cirujano torácico</a> en Santiago, tiene más de 19 años de experiencia en simpatectomía torácica. La evaluación puede ser presencial o por telemedicina.</p>
""",
}

# Referencias que las FAQ de la página palmar llevan en el acordeón (no en el JSON-LD)
REF_FAQ = {"¿Las manos quedan demasiado secas?": 4, "¿El sudor de manos puede volver?": 5,
           "¿El sudor de axilas puede volver después de operar?": 3}


def cuerpo(p):
    c = p["cuerpo"].replace("<h2>Contraindicaciones</h2>", '<h2 id="contraindicaciones">Contraindicaciones</h2>')
    c = c.replace("<h2>Efectos secundarios</h2>", '<h2 id="efectos-secundarios">Efectos secundarios</h2>')
    items = []
    for q, a in p["faq"]:
        n = REF_FAQ.get(q)
        sup = f'<sup><a href="#ref-{n}">{n}</a></sup>' if n else ""
        items.append(f'''        <div class="faq-item">
          <button class="faq-q" type="button">{q}<span class="faq-arrow">+</span></button>
          <div class="faq-a">{a}{sup}</div>
        </div>''')
    refs = "\n".join(f'      <li id="ref-{i}">{t} <a href="https://doi.org/{d}" target="_blank" rel="noopener">doi.org/{d}</a></li>'
                     for i, (t, d) in enumerate(p["refs"], 1))
    return (f'<section class="prose-section">\n  <div class="prose prose--cirugia">{c}\n    <h2>Preguntas frecuentes</h2>\n'
            f'    <div class="faq-list">\n' + "\n".join(items) + "\n    </div>\n\n"
            f'    <h2>{"Referencia" if len(p["refs"]) == 1 else "Referencias"}</h2>\n    <ol class="refs">\n{refs}\n    </ol>\n  </div>\n</section>\n')


def jsonld(t, p):
    m = re.search(r'(<script type="application/ld\+json">)(.*?)(</script>)', t, re.S)
    d = json.loads(m[2])
    url = f"{BASE}/{p['ruta']}/"
    g = []
    for n in d["@graph"]:
        tipo = n["@type"]
        if tipo == "MedicalWebPage":
            n.update({"@id": url + "#webpage", "url": url, "name": p["nombre"], "description": p["desc"],
                      "lastReviewed": REVISION, "dateModified": REVISION})
            if "condicion" in p:
                n["about"] = {"@id": url + "#" + p["ruta"]}
        elif tipo == "MedicalCondition" and "condicion" in p:
            n = {"@type": "MedicalCondition", "@id": url + "#" + p["ruta"], "name": p["condicion"][0],
                 "alternateName": p["condicion"][1]}
        elif tipo == "FAQPage":
            n["@id"] = url + "#faq"
            n["mainEntityOfPage"] = {"@id": url + "#webpage"}
            n["mainEntity"] = [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
                               for q, a in p["faq"]]
        elif tipo == "MedicalProcedure":
            if "condicion" in p:
                continue
            n.update({
                "name": "Simpatectomía torácica por videotoracoscopía",
                "alternateName": "Simpaticotomía",
                "description": p["desc"],
                "howPerformed": "Dos incisiones a la altura de la axila, una de 3 mm y otra de 5 mm, por las que se introducen la cámara y el instrumento con el que se secciona la cadena simpática torácica, a ambos lados del tórax. Duración menor a una hora, anestesia general y régimen ambulatorio.",
                "bodyLocation": "Cadena simpática torácica",
            })
        g.append(n)
    d["@graph"] = g
    return t[:m.start(2)] + "\n" + json.dumps(d, ensure_ascii=False, indent=2) + "\n  " + t[m.end(2):]


def pagina(t, p):
    url = f"{BASE}/{p['ruta']}/"
    vieja = re.search(r'<link rel="canonical" href="([^"]+)"', t)[1]
    cab, resto = t.split('<script type="application/ld+json">', 1)
    cab = cab.replace(vieja, url)
    cab = re.sub(r"<title>.*?</title>", f"<title>{p['titulo']}</title>", cab)
    cab = re.sub(r'(<meta (?:property|name)="(?:og|twitter):title" content=")[^"]*', lambda m: m[1] + p["titulo"], cab)
    cab = re.sub(r'(<meta (?:property|name)="(?:og:|twitter:)?description" content=")[^"]*', lambda m: m[1] + p["desc"], cab)
    cab = re.sub(r'(<meta (?:property|name)="(?:og|twitter):image" content=")[^"]*', lambda m: f"{m[1]}{BASE}/assets/{p['imagen']}", cab)
    t = jsonld(cab + '<script type="application/ld+json">' + resto, p)
    a = t.index('<header class="page-hero')
    b = t.index("<!-- ===== CONTACTO")
    img, w, h = p.get("foto", (p["imagen"], 1280, 500))
    foto = f'  <figure class="page-hero__foto"><img src="/assets/{img}" alt="{p["alt"]}" width="{w}" height="{h}" decoding="async"></figure>\n'
    hero = (f'<header class="page-hero page-hero--foto">\n  <div class="page-hero__inner">\n    <h1>{p["nombre"]}</h1>\n'
            f'    <p class="lede">{p["lede"]}</p>\n  </div>\n{foto}</header>\n')
    return t[:a] + hero + cuerpo(p) + t[b:]


def main():
    f = SITIO / CIRUGIA["ruta"] / "index.html"
    t = pagina(f.read_text(encoding="utf-8"), CIRUGIA)
    f.write_text(t, encoding="utf-8")
    for p in (PALMAR, AXILAR):
        g = SITIO / p["ruta"] / "index.html"
        g.parent.mkdir(exist_ok=True)
        g.write_text(pagina(t, p), encoding="utf-8")


if __name__ == "__main__":
    main()
