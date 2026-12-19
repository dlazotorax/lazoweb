#!/usr/bin/env python3
"""Videos que parten solos respetan «Reducir movimiento» (prefers-reduced-motion).

Si la persona tiene activada esa opción en su sistema, el video no arranca solo:
muestra su portada con los controles y parte cuando lo tocan. Para el resto no
cambia nada.

Cubre los tres reproductores automáticos de la red:
  1. <video class="vid-auto"> con IntersectionObserver (rats: resecciones, ICG,
     mediastino, timectomía, esofagectomía).
  2. <iframe class="yt-auto"> de YouTube con IntersectionObserver (rats ICG).
  3. <video data-src> que se carga al llegar a la sección (portada de broncoscopia).
  4. Un solo <video data-src> (portada de rats).

Idempotente. Correr después de regenerar páginas desde _design/: los generadores
no lo incluyen. `audit.py` falla si una página con video automático no lo respeta.

Uso: python3 scripts/movimiento.py [--check]
"""
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
DIST = RAIZ / "dist"
RM = "matchMedia('(prefers-reduced-motion: reduce)').matches"

REEMPLAZOS = [
    # 1. <video class="vid-auto">
    (
        "if(!('IntersectionObserver' in window)){v.setAttribute('controls','');return;}",
        "if(!('IntersectionObserver' in window)||" + RM + "){v.setAttribute('controls','');return;}",
    ),
    # 2. <iframe class="yt-auto"> (YouTube trae su propio botón de reproducir)
    (
        "if(!f||!('IntersectionObserver' in window))return;",
        "if(!f||!('IntersectionObserver' in window)||" + RM + ")return;",
    ),
    # 3. <video data-src>: se deja la fuente puesta (preload="none": no descarga hasta que lo tocan)
    (
        "if (!vs.length) return;",
        "if (!vs.length) return;\n"
        "      if (window." + RM + ") {\n"
        "        vs.forEach(function (v) {\n"
        "          var so = document.createElement('source');\n"
        "          so.src = v.dataset.src; so.type = 'video/mp4';\n"
        "          v.appendChild(so); v.setAttribute('controls', '');\n"
        "        });\n"
        "        return;\n"
        "      }",
    ),
    # 4. Un solo <video data-src> (portada de rats): se deja la fuente y se anula v
    (
        "var v = document.querySelector('video[data-src]');",
        "var v = document.querySelector('video[data-src]');\n"
        "      if (v && window." + RM + ") {\n"
        "        var so = document.createElement('source');\n"
        "        so.src = v.dataset.src; so.type = 'video/mp4';\n"
        "        v.appendChild(so); v.setAttribute('controls', ''); v = null;\n"
        "      }",
    ),
]

MARCAS = ("video.vid-auto", "iframe.yt-auto", "video[data-src]")


def autoplay(texto):
    return "IntersectionObserver" in texto and any(m in texto for m in MARCAS)


def procesar(check=False):
    """Páginas con video automático que no respetan prefers-reduced-motion."""
    pendientes = []
    for pagina in sorted(DIST.glob("*/**/*.html")):
        texto = pagina.read_text(encoding="utf-8")
        if not autoplay(texto):
            continue
        nuevo = texto
        for viejo, bueno in REEMPLAZOS:
            if bueno not in nuevo:
                nuevo = nuevo.replace(viejo, bueno)
        # Quedan reproductores sin la guarda: un patrón que este script no conoce.
        sin_guarda = any(viejo in nuevo and bueno not in nuevo for viejo, bueno in REEMPLAZOS)
        falta = RM not in nuevo or sin_guarda
        rel = pagina.relative_to(DIST).as_posix()
        if check:
            if RM not in texto or any(v in texto and b not in texto for v, b in REEMPLAZOS):
                pendientes.append(rel)
            continue
        if nuevo != texto:
            pagina.write_text(nuevo, encoding="utf-8")
            pendientes.append(rel)
        if falta:
            print(f"  ! {rel}: reproductor automático con un patrón desconocido; revisar a mano")
    return pendientes


if __name__ == "__main__":
    check = "--check" in sys.argv
    c = procesar(check)
    for r in c:
        print(("  ✗ video automático sin reduced-motion: " if check else "  ✓ ") + r)
    print(f"{len(c)} {'páginas pendientes' if check else 'páginas actualizadas'}")
    sys.exit(1 if (check and c) else 0)
