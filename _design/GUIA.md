# Guía de diseño — red Dr. David Lazo Pérez

Checklist para **páginas nuevas y páginas regeneradas**. No se aplica hacia atrás a diseños ya
aprobados (F2 de cancerpulmonar, tipografía del hub en broncoscopia, espaciado de rats). Las reglas
de contenido mandan y están en `ESTADO.md` §1-§2. Esta guía no las repite.

Adaptada de Taste Skill 2.6 (github.com/leonxlnx/taste-skill, licencia MIT). David revisó y aprobó
las reglas una por una el 19-dic-2026. Las que descartó están al final.

## A. Texto
- [ ] **Portada legible en 3 segundos:** qué es, un dato que la imagen no dice y la acción siguiente. Como máximo un párrafo.
- [ ] **Un hecho nuevo por sección.** Si una sección repite a otra, se elimina.
- [ ] **Botones de 2 a 4 palabras**, con verbo y objeto («Reservar consulta»). Cada botón se tiene que entender leído solo.
- [ ] **© con el año en curso** en el pie. `audit.py` avisa si no. Las citas tipo «© 2024, American College of Surgeons» no cuentan.

## B. Gráficos de evidencia
- [ ] Antes de dibujar, completar la frase «en un segundo se debe ver…». Si la idea es un solo número, va como texto. Si hay que consultar valores, va en tabla.
- [ ] Barras desde cero y en una sola escala. Cada barra lleva su valor rotulado. Sin leyenda de colores.
- [ ] Un solo color de acento.
- [ ] Unidades, n y fuente visibles. Los valores también van escritos en el HTML.
- Referencia: las barras de sobrevida por estadio de cancerpulmonar.cl/sobrevida ya cumplen todo esto.

## C. Imágenes
- [ ] **Manda una sola imagen** por sección. Se recorta según el sujeto (`object-position`), no al centro.
- [ ] **Recorte propio para móvil** cuando el sujeto se pierde (`<picture>` con fuente bajo 700 px).
- [ ] **`width` y `height` intrínsecos** en cada `<img>`. `scripts/medidas.py` los agrega y `audit.py` falla si faltan.
- [ ] `alt` describe lo que se ve. No se difuminan monitores; los datos del paciente se quitan recortando.
- [ ] Nunca usar una foto de banco presentada como propia. Si quitar una imagen no cambia nada, se quita.

## D. Movimiento y accesibilidad
- [ ] **Los videos que parten solos respetan `prefers-reduced-motion`.** Con esa opción activada, el video muestra su portada con controles. `scripts/movimiento.py` lo agrega y `audit.py` falla si falta.
- [ ] No apagar el contorno de foco (`outline: none`) sin un `:focus-visible` que lo reemplace.
- [ ] Revisión visual a **1440 px, 390 px y 320 px con zoom**, mirando tildes, cortes de línea, menús y recortes.

## Descartado (no reproponer)
- **Palabras vetadas** (*vanguardia, de última generación…*). David decidió el 19-dic dejar como están las frases actuales de /perfil, de la portada del hub y de la tarjeta 02 de rats.
- **Formas vetadas** (preguntas que se responden solas, gerundio colgado, exclamaciones). No hay casos fuera de hiperhidrosis.cl, que está congelado.
- **No inventar resultados ni urgencia.** Ya lo cubre `ESTADO.md` §1.1.
- **De Taste Skill no se usa:** el mínimo de 8 secciones; sus scripts (`style.mjs`, `look.mjs`) y su *hook* automático; las prohibiciones de etiquetas monoespaciadas, de numeración 01/02 y de tríos de tarjetas, porque contradicen diseños aprobados; la foto de banco como relleno; los datos «asumidos».
