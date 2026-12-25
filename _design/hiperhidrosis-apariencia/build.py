#!/usr/bin/env python3
"""Aplica la apariencia nueva a hiperhidrosis.cl. Se puede correr varias veces.

- Todas las páginas: hoja apariencia.css, índice lateral, logotipo legible, menú y pie.
- Portada: cabecera con las cuatro zonas, qué es, tratamientos por grado, cirugía y test.
El texto de la portada es el que ya estaba publicado; el bloque de cirugía repite datos de
/cirugia-hiperhidrosis/. Correr después de _design/hiperhidrosis-simpatectomia/build.py.
"""
import re
from pathlib import Path

from PIL import Image

SITIO = Path(__file__).resolve().parents[2] / "dist" / "hiperhidrosis"
MARCA = '<img src="/assets/logo-mano.png" alt="" width="98" height="96" loading="{carga}" decoding="async"><span class="logo-texto"><b>hiper</b>hidrosis.cl</span>'

GOTA = '<svg viewBox="0 0 17 23" aria-hidden="true"{c}><path d="M8.5 0C8.5 0 0 9.5 0 14.8a8.5 8.2 0 0 0 17 0C17 9.5 8.5 0 8.5 0Z"/></svg>'

ZONAS = [
    ("/hiperhidrosis-palmar/", "sudor-palma-mano.jpg", "Palma de una mano con una gota de sudor", "Manos", "Hiperhidrosis palmar", (1280, 500), "34% center"),
    ("/hiperhidrosis-axilar/", "zona-axilar.jpg", "Camisa azul con una mancha de sudor en la axila", "Axilas", "Hiperhidrosis axilar", (1280, 500), "72% center"),
    ("/hiperhidrosis-facial/", "zona-palmar.jpg", "Hombre que se seca el sudor de la frente", "Cara", "Hiperhidrosis facial", (1280, 500), "22% center"),
    ("/2021/01/12/por-que-me-sudan-tanto-los-pies/", "post-pies.jpg", "Pies descalzos sobre una superficie mojada", "Pies", "Hiperhidrosis plantar", (1080, 675), "50% center"),
]

NIVELES = [
    ("Leve", [("/hiperhidrosis-localizada-leve/", "Antitranspirantes médicos", "Soluciones tópicas de primera línea para casos leves.")]),
    ("Moderada", [
        ("/hiperhidrosis-localizada-moderada/", "Toxina botulínica", "Bloquea la señal que activa las glándulas; muy eficaz en axilas y manos."),
        ("/hiperhidrosis-localizada-moderada/", "Iontoforesis", "Corriente suave a través del agua, ideal para manos y pies."),
        ("/hiperhidrosis-localizada-moderada/", "Medicación oral", "Anticolinérgicos para casos generalizados, siempre supervisados.")]),
    ("Severa", [("/cirugia-hiperhidrosis/", "Cirugía: simpatectomía", "Opción definitiva para casos severos seleccionados.")]),
]


def zonas():
    return "\n".join(
        f'    <a class="zona" href="{u}"><img src="/assets/{f}" alt="{alt}" width="{w}" height="{h}" style="object-position:{pos}"'
        f'{" fetchpriority=" + chr(34) + "high" + chr(34) if i == 0 else ""} decoding="async"><span>{n}<small>{d}</small></span></a>'
        for i, (u, f, alt, n, d, (w, h), pos) in enumerate(ZONAS))


def niveles():
    out = []
    for i, (n, ts) in enumerate(NIVELES, 1):
        g = "".join(GOTA.format(c=' class="si"' if k < i else "") for k in range(3))
        li = "\n".join(f'      <li><a href="{u}">{t}</a><p>{d}</p></li>' for u, t, d in ts)
        out.append(f'  <div class="nivel">\n    <h3>{n}<span class="gotas">{g}</span></h3>\n    <ul>\n{li}\n    </ul>\n  </div>')
    return "\n".join(out)


def portada():
    return f'''<header class="portada" id="top">
  <div class="portada__texto">
    <h1>La sudoración excesiva tiene tratamiento</h1>
    <div>
      <p>Manos, axilas, pies o rostro que transpiran sin control. Conoce las causas y las alternativas reales para recuperar tu vida diaria.</p>
      <div class="portada__botones">
        <a href="#contacto" class="btn-pill">Agendar hora</a>
        <a href="/test-nivel-de-severidad/" class="btn-linea">Hacer el test</a>
      </div>
    </div>
  </div>
  <div class="zonas">
{zonas()}
  </div>
</header>

<section id="que-es" class="seccion dos">
  <h2>¿Qué es la hiperhidrosis?</h2>
  <div>
    <p>Es un trastorno producido por la <strong>sobreestimulación del sistema nervioso simpático</strong>, parte del sistema nervioso autónomo que comanda las funciones no conscientes del organismo. Esto provoca un aumento de la sudoración, especialmente en <strong>cara, axilas, manos y pies</strong>.</p>
    <p>No depende del calor ni del esfuerzo físico, y puede afectar de forma importante la vida social, laboral y emocional de quien la padece.</p>
    <dl class="tipos">
      <div><dt>Primaria</dt><dd>Localizada y sin causa aparente; suele iniciar en la infancia o adolescencia.</dd></div>
      <div><dt>Secundaria</dt><dd>Asociada a otra condición o medicamento; puede afectar todo el cuerpo.</dd></div>
    </dl>
    <a class="enlace" href="/sobre-la-hiperhidrosis/">Causas, tipos y diagnóstico</a>
  </div>
</section>

<section id="tratamientos" class="seccion niveles">
  <div class="dos">
    <h2>Tratamientos según severidad</h2>
    <p>Existen numerosas alternativas, desde desodorantes especiales hasta la cirugía. La elección depende de la localización y la severidad de cada caso.</p>
  </div>
{niveles()}
  <div class="niveles__pie">
    <p><strong>¿Cuál es para ti?</strong> La severidad y la zona definen el tratamiento. Agenda una evaluación y definamos tu plan.</p>
    <a class="btn-pill" href="#contacto">Agendar evaluación</a>
  </div>
</section>

<section id="cirugia" class="seccion operacion">
  <img src="/assets/cirugia-videotoracoscopia.jpg" alt="Ilustración de una cirugía por videotoracoscopía" width="1200" height="611" loading="lazy" decoding="async">
  <div class="operacion__texto">
    <h2>Simpatectomía por hiperhidrosis</h2>
    <p>Es la cirugía de la hiperhidrosis severa de manos y axilas. La realiza el Dr. David Lazo Pérez, <a href="https://cirugiatoracica.cl/perfil">cirujano torácico</a> en Santiago, con más de 19 años de experiencia en simpatectomía torácica.</p>
    <dl class="datos">
      <div><dt>Dos incisiones por lado, en la axila</dt><dd>3 mm y 5 mm</dd></div>
      <div><dt>Duración, ambos lados</dt><dd>&lt; 1 hora</dd></div>
      <div><dt>Alta</dt><dd>El mismo día</dd></div>
      <div><dt>Vuelta a la vida cotidiana</dt><dd>24 a 48 horas</dd></div>
    </dl>
    <a class="enlace" href="/cirugia-hiperhidrosis/">Cómo es la cirugía</a>
  </div>
</section>

<section id="test" class="seccion test-seccion">
  <div>
    <h2>Test de nivel de severidad</h2>
    <p>Responde unas breves preguntas y conoce qué tan severa es tu sudoración. Una orientación inicial antes de tu consulta.</p>
  </div>
  <a href="/test-nivel-de-severidad/" class="btn-pill">Hacer el test</a>
</section>

'''


# Menú: dos entradas a los tratamientos, por zona del cuerpo y por severidad
MENU_ZONA = [
    ("/hiperhidrosis-palmar/", "Manos", "Hiperhidrosis palmar"),
    ("/hiperhidrosis-axilar/", "Axilas", "Hiperhidrosis axilar"),
    ("/hiperhidrosis-facial/", "Cara", "Hiperhidrosis facial"),
    ("/2021/01/12/por-que-me-sudan-tanto-los-pies/", "Pies", "Hiperhidrosis plantar"),
    ("/rubor-facial-patologico/", "Rubor facial", "Enrojecimiento de la cara"),
]
MENU_GRADO = [
    ("/hiperhidrosis-localizada-leve/", "Leve", "Antitranspirantes médicos"),
    ("/hiperhidrosis-localizada-moderada/", "Moderada", "Toxina botulínica, iontoforesis, medicación oral"),
    ("/hiperhidrosis-localizada-severa/", "Severa", "Cirugía: simpatectomía"),
    ("/test-nivel-de-severidad/", "¿Cuál es la mía?", "Test de nivel de severidad"),
]
MENUS = [("zona", "Por zona", MENU_ZONA), ("severidad", "Por severidad", MENU_GRADO)]
CARET = '<span class="nav-drop__caret" aria-hidden="true">▾</span>'


def items(lista, sangria):
    return "".join(f'{sangria}<li><a href="{u}">{a}<small>{b}</small></a></li>\n' for u, a, b in lista)


def menu(t):
    esc = "".join(f'''    <div class="nav-drop">
      <button type="button" class="navlink-d nav-drop__btn" aria-haspopup="true" aria-expanded="false" aria-controls="drop-{i}">{n}{CARET}</button>
      <ul class="nav-drop__menu" id="drop-{i}">
{items(l, "        ")}      </ul>
    </div>
''' for i, n, l in MENUS)
    mov = "".join(f'''  <div class="mnav-drop">
    <button type="button" class="mnav-drop__btn" aria-haspopup="true" aria-expanded="false" aria-controls="mdrop-{i}">{n}{CARET}</button>
    <ul class="mnav-drop__menu" id="mdrop-{i}" hidden>
{items(l, "        ")}    </ul>
  </div>
''' for i, n, l in MENUS)
    t = re.sub(r'(?<=class="navlink-d">¿Qué es\?</a>\n).*?(?= *<a href="/cirugia-hiperhidrosis/" class="navlink-d">)', lambda m: esc, t, count=1, flags=re.S)
    t = re.sub(r'(<div class="mobile-nav".*?<a href="/sobre-la-hiperhidrosis/">¿Qué es\?</a>\n).*?(?=  <a href="/cirugia-hiperhidrosis/">Cirugía</a>)', lambda m: m[1] + mov, t, count=1, flags=re.S)
    # El test queda dentro de «Por severidad»; cirugiatoracica.cl sigue en el pie
    t = re.sub(r'\n *<a href="/test-nivel-de-severidad/"(?: class="navlink-d")?>Test</a>', "", t)
    t = re.sub(r'\n *<a href="https://cirugiatoracica\.cl"(?: class="navlink-d")?>cirugiatoracica\.cl</a>', "", t)
    # Pie: los mismos dos grupos
    cols = "".join(f'''    <div>
      <div class="footer-col__title">{n}</div>
      <div class="footer-col__links">
{"".join(f'        <a href="{u}" class="flink">{("Rubor facial patológico" if "rubor" in u else b) if i == "zona" else "Hiperhidrosis " + a.lower() if u.startswith("/hiper") else b}</a>{chr(10)}' for u, a, b in l)}      </div>
    </div>
''' for i, n, l in MENUS)
    t = re.sub(r'    <div>\n      <div class="footer-col__title">Por (?:zona|severidad)</div>.*?\n    </div>\n', "", t, flags=re.S)
    t = t.replace('    <div>\n      <div class="footer-col__title">Navegación</div>', cols + '    <div>\n      <div class="footer-col__title">Navegación</div>')
    for u in ("/#tratamientos", "/rubor-facial-patologico/", "/test-nivel-de-severidad/"):
        t = re.sub(rf'\n *<a href="{re.escape(u)}" class="flink">(?:Tratamientos|Rubor facial patológico|Test de severidad)</a>(?=\n *<a href="/(?:cirugia|rubor|test|blog))', "", t)
    return t


def comun(t):
    if "apariencia.css" not in t:
        t = t.replace('<link rel="stylesheet" href="/assets/site.css">', '<link rel="stylesheet" href="/assets/site.css">\n  <link rel="stylesheet" href="/assets/apariencia.css">')
        t = t.replace('<script src="/assets/nav.js" defer></script>', '<script src="/assets/nav.js" defer></script>\n  <script src="/assets/indice.js" defer></script>')
    t = re.sub(r'<img src="/assets/logo-hd\.png"[^>]*>', MARCA.format(carga="eager"), t)
    t = re.sub(r'<img src="/assets/logo-footer\.png"[^>]*>', f'<div class="site-footer__marca">{MARCA.format(carga="lazy")}</div>', t)
    t = re.sub(r'\n *<a href="/rubor-facial-patologico/"(?: class="navlink-d")?>Rubor facial</a>', "", t)  # sigue en «Tratamientos» y en el pie
    t = re.sub(r'(?m)^( *)<li><a href="/hiperhidrosis-palmar/">Hiperhidrosis palmar \(manos\)</a></li>\n(?! *<li><a href="/hiperhidrosis-axilar/">)',
               lambda m: m[0] + m[1] + '<li><a href="/hiperhidrosis-axilar/">Hiperhidrosis axilar (axilas)</a></li>\n', t)
    t = menu(t)
    # Las miniaturas de 400 px se ven borrosas a este tamaño: se usa la foto grande del mismo artículo
    def grande(m):
        w, h = Image.open(SITIO / "assets" / f"post-{m[1]}.jpg").size
        return f'src="/assets/post-{m[1]}.jpg"{m[2]}width="{w}" height="{h}"'
    return re.sub(r'src="/assets/thumb-([\w-]+)\.jpg"([^>]*?)width="\d+" height="\d+"', grande, t)


def main():
    n = 0
    for f in sorted(SITIO.rglob("*.html")):
        o = f.read_text(encoding="utf-8")
        t = comun(o)
        if f.parent == SITIO:
            nav = re.search(r'<nav class="site-nav">.*?</nav>\s*<div class="mobile-nav".*?\n</div>\n', t, re.S)[0]
            a = t.index("<body>") + len("<body>\n")
            t = t[:a] + nav + portada() + t[t.index("<!-- ===== BLOG ===== -->"):]
            t = t.replace('<script src="/assets/home.js" defer></script>\n', "")
        if t != o:
            f.write_text(t, encoding="utf-8")
            n += 1
    print(f"{n} páginas actualizadas")


if __name__ == "__main__":
    main()
