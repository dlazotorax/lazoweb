#!/usr/bin/env python3
"""Videos explicativos para pacientes del canal @david-lazo-torax, uno por página principal.

Portada propia que enlaza a YouTube; al tocarla se carga el reproductor (youtube-nocookie)
en el mismo lugar, así la página no baja nada de YouTube antes del clic. El VideoObject va
solo en la página principal de cada video y repite el texto visible.

Subtítulos de YouTube: `cc=1` parte con ellos (EBUS); `cc=0` parte sin ellos, porque el video ya
los trae en la imagen. YouTube no ofrece un parámetro para apagarlos: se hace con la API del
reproductor al empezar, y el visitante puede volver a encenderlos.

Idempotente: reemplaza lo que haya entre los marcadores. Uso: python3 scripts/videospacientes.py
"""
import json
import re
from pathlib import Path

DIST = Path(__file__).resolve().parent.parent / "dist"

VIDEOS = [
    dict(
        pagina="broncoscopia/ebus.html", url="https://broncoscopia.cl/ebus", id="fzQKtF-7_Ig", cc=1,
        img="imgs/video-ebus", clase="vp-br", h="h3",
        titulo="Qué es el EBUS y para qué sirve",
        texto="El EBUS es una broncoscopía con un ultrasonido en la punta. Permite ver los ganglios del mediastino, en el centro del tórax, y tomar una muestra con una aguja fina, sin incisiones.",
        dur="PT1M10S", visible="1:10", fecha="2026-12-25T04:40:20-08:00", dia="25 de diciembre de 2026",
        antes='        <p class="sec-eyebrow" style="margin-bottom:0.75rem;">Equipo</p>\n',
        abre="", cierra="",
    ),
    dict(
        pagina="cancerpulmonar/nodulo-pulmonar.html", url="https://cancerpulmonar.cl/nodulo-pulmonar", id="GiTUrT9FwiM", cc=0,
        img="imgs/video-nodulo", clase="vp-cp", h="h2",
        titulo="Nódulo pulmonar sospechoso: cómo se estudia, paso a paso",
        texto="TAC, PET-CT y un comité multidisciplinario definen el camino para cada paciente: seguimiento, biopsia por EBUS, punción o broncoscopía con navegación, o cirugía directa.",
        dur="PT2M40S", visible="2:40", fecha="2026-12-21T16:58:50-08:00", dia="21 de diciembre de 2026",
        antes='<section class="section"><div class="wrap">\n  <h2 class="h2">¿Qué puede ser un nódulo?</h2>',
        abre='<section class="section"><div class="wrap">\n', cierra="</div></section>\n\n",
    ),
    dict(
        pagina="rats/index.html", url="https://rats.cl/", id="43iKgs66RbI", cc=0,
        img="imgs/video-dia-cirugia", clase="vp-ra", h="h3",
        titulo="El día de tu cirugía robótica de pulmón: qué ocurre en el pabellón",
        texto="Qué ocurre, paso a paso, el día de una lobectomía pulmonar robótica: la conversación con el anestesista, la organización del pabellón y las siete personas que participan, la conexión de los brazos robóticos, el trabajo del cirujano en la consola y el despertar en la sala de recuperación.",
        dur="PT2M28S", visible="2:28", fecha="2026-12-20T08:01:23-08:00", dia="20 de diciembre de 2026",
        antes='    </section>\n\n    <section class="sec" id="procedimientos">',
        abre="", cierra="",
    ),
]

BASE = """.vp{display:grid;grid-template-columns:minmax(0,1.55fr) minmax(0,1fr);gap:36px;align-items:center}
.vp-m{position:relative;aspect-ratio:16/9;overflow:hidden;background:#0b0b0b}
.vp-m a,.vp-m iframe{position:absolute;inset:0;display:block;width:100%;height:100%;border:0}
body:not(#r) .vp .vp-m picture>img{width:100%!important;height:100%!important;max-width:none!important;max-height:none!important;margin:0!important;border-radius:0!important;object-fit:cover;display:block}
.vp-p{position:absolute;left:50%;top:50%;width:76px;height:76px;margin:-38px 0 0 -38px;border-radius:50%;background:var(--vp);display:flex;align-items:center;justify-content:center;box-shadow:0 0 0 4px #fff}
.vp-p svg{width:30px;height:30px;margin-left:5px;fill:#fff}
.vp-m a:hover .vp-p,.vp-m a:focus-visible .vp-p{background:#0b0b0b}
.vp-m a:focus-visible{outline:4px solid var(--vp);outline-offset:-4px}
.vp-d{font-size:14px;margin-top:14px}.vp-d a{white-space:nowrap}
@media(max-width:860px){.vp{grid-template-columns:minmax(0,1fr);gap:20px}.vp-p{width:48px;height:48px;margin:-24px 0 0 -24px}.vp-p svg{width:19px;height:19px;margin-left:3px}}
"""
PROPIO = {
    "vp-br": """.vp-br{--vp:var(--teal);grid-template-columns:minmax(0,1fr);gap:18px;margin:0 0 2.5rem}
.vp-br .vp-m{border-radius:12px}
.vp-br h3{font-size:1.25rem;font-weight:700;margin-bottom:.5rem}
.vp-br .vp-x{font-size:1rem;line-height:1.7;color:var(--slate)}
.vp-br .vp-d{color:var(--muted)}.vp-br .vp-d a{color:var(--teal-dark);font-weight:600}
""",
    "vp-cp": """.vp-cp{--vp:var(--accent-text);background:var(--soft);border-radius:var(--r-l);padding:28px}
.vp-cp .vp-m{border-radius:var(--r-m)}
.vp-cp h2{font-size:clamp(25px,2.6vw,32px);font-weight:800;margin-bottom:14px}
.vp-cp .vp-x{font-size:17px;line-height:1.65}
.vp-cp .vp-d{color:var(--muted)}
@media(max-width:700px){.vp-cp{padding:18px 18px 24px}}
""",
    "vp-ra": """.vp-ra{--vp:var(--accent);margin-top:56px}
.vp-ra .vp-m{border:2px solid var(--ink)}
.vp-ra h3{font-family:var(--sans);font-size:25px;line-height:1.25;font-weight:700;margin-bottom:14px}
.vp-ra .vp-x{font-size:16px;line-height:1.65}
.vp-ra .vp-d{color:var(--ink-2)}
""",
}
JS = """<script>document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('.vp-m a');if(!a||e.metaKey||e.ctrlKey||e.shiftKey)return;e.preventDefault();var cc=a.dataset.cc==='1',f=document.createElement('iframe');f.src='https://www.youtube-nocookie.com/embed/'+a.dataset.yt+'?autoplay=1&rel=0&playsinline=1'+(cc?'&cc_load_policy=1&cc_lang_pref=es-419':'&enablejsapi=1&origin='+encodeURIComponent(location.origin));f.title=a.dataset.t;f.allow='autoplay; encrypted-media; picture-in-picture; fullscreen';f.allowFullscreen=true;f.referrerPolicy='strict-origin-when-cross-origin';if(!cc){var y='https://www.youtube-nocookie.com',ok=false,m=function(o){if(f.contentWindow)f.contentWindow.postMessage(JSON.stringify(o),y)};f.addEventListener('load',function(){m({event:'listening',id:1,channel:'widget'})});window.addEventListener('message',function(v){if(ok||v.source!==f.contentWindow||v.origin!==y)return;var d;try{d=JSON.parse(v.data)}catch(x){return}if(d.info&&(d.info===1||d.info.playerState===1)){ok=true;[0,300,1000,2500].forEach(function(s){setTimeout(function(){m({event:'command',func:'unloadModule',args:['captions']})},s)})}})}a.parentNode.replaceChild(f,a);f.focus();});</script>"""


def bloque(v):
    yt = f"https://www.youtube.com/watch?v={v['id']}"
    return f"""<!-- video-paciente -->
{v['abre']}<div class="vp {v['clase']}" id="video">
  <div class="vp-m"><a href="{yt}" target="_blank" rel="noopener" data-yt="{v['id']}" data-cc="{v['cc']}" data-t="{v['titulo']} — Dr. David Lazo Pérez" aria-label="Reproducir el video: {v['titulo']}"><picture><source srcset="{v['img']}.webp" type="image/webp"><img src="{v['img']}.jpg" alt="" width="1280" height="720" loading="lazy" decoding="async"></picture><span class="vp-p" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M5 3l16 9-16 9z"/></svg></span></a></div>
  <div><{v['h']}>{v['titulo']}</{v['h']}><p class="vp-x">{v['texto']}</p><p class="vp-d">Video animado · {v['visible']} · {v['dia']} · <a href="{yt}" target="_blank" rel="noopener">Ver en YouTube →</a></p></div>
</div>
{JS}
{v['cierra']}<!-- /video-paciente -->
"""


def cabeza(v):
    dom = v["url"].split("/")[2]
    ld = {
        "@context": "https://schema.org", "@type": "VideoObject", "@id": v["url"] + "#video",
        "name": v["titulo"], "description": v["texto"], "uploadDate": v["fecha"], "duration": v["dur"],
        "thumbnailUrl": f"https://{dom}/{v['img']}.jpg",
        "embedUrl": f"https://www.youtube-nocookie.com/embed/{v['id']}",
        "url": f"https://www.youtube.com/watch?v={v['id']}", "inLanguage": "es-CL",
        "creator": {"@id": "https://cirugiatoracica.cl/#david-lazo"},
    }
    return ("<!-- video-paciente-head -->\n<style>\n" + BASE + PROPIO[v["clase"]] + "</style>\n"
            '<script type="application/ld+json">\n' + json.dumps(ld, ensure_ascii=False, indent=2)
            + "\n</script>\n<!-- /video-paciente-head -->\n")


for v in VIDEOS:
    p = DIST / v["pagina"]
    t = p.read_text(encoding="utf-8")
    for m in ("video-paciente-head", "video-paciente"):
        t = re.sub(rf"<!-- {m} -->.*?<!-- /{m} -->\n", "", t, flags=re.S)
    assert t.count(v["antes"]) == 1, (v["pagina"], t.count(v["antes"]))
    t = t.replace(v["antes"], bloque(v) + v["antes"])
    t = t.replace("</head>", cabeza(v) + "</head>", 1)
    p.write_text(t, encoding="utf-8")
    print("ok", v["pagina"])
