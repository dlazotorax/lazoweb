# Figura «Timo y miastenia gravis»: un esquema, timo → anticuerpos → unión neuromuscular
NEG, GRIS, NAR, AZ = "#0B0B0B", "#3A3A3A", "#C4500E", "#0E7490"
FF = 'font-family="Public Sans,sans-serif"'
def T(x, y, s, size=15, w=400, c=GRIS, anchor="start"):
    return f'<text x="{x}" y="{y}" {FF} font-size="{size}" font-weight="{w}" fill="{c}" text-anchor="{anchor}">{s}</text>'
def Y(x, y, rot=0, c=NAR, s=1.0):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})" stroke="{c}" stroke-width="3" stroke-linecap="round" fill="none">'
            f'<path d="M0 0 L0 -11 M0 -11 L-7 -19 M0 -11 L7 -19"/></g>')

def esquema():
    c = []
    # tórax (vista frontal esquemática)
    c.append(f'<path d="M134 18 L134 40 Q96 50 40 62 Q22 70 20 100 L18 300 M166 18 L166 40 Q204 50 260 62 Q278 70 280 100 L282 300" fill="none" stroke="{GRIS}" stroke-width="1.2" opacity="0.5"/>')
    for i in range(7):
        y = 78 + i * 30
        c.append(f'<path d="M140 {y} Q92 {y-10} 46 {y+30}" fill="none" stroke="{GRIS}" stroke-width="1" opacity="0.28"/>')
        c.append(f'<path d="M160 {y} Q208 {y-10} 254 {y+30}" fill="none" stroke="{GRIS}" stroke-width="1" opacity="0.28"/>')
    c.append(f'<path d="M146 64 Q104 52 62 58 M154 64 Q196 52 238 58" fill="none" stroke="{GRIS}" stroke-width="4" stroke-linecap="round" opacity="0.4"/>')
    # pulmones con cisuras (derecho a la izquierda del observador; escotadura cardiaca en el izquierdo)
    c.append(f'<path d="M136 80 Q112 70 92 88 Q50 132 42 214 Q38 266 66 282 Q100 292 126 274 Q118 236 122 200 Q132 160 136 126 Z" fill="#F6F5F1" stroke="{GRIS}" stroke-width="1.4"/>')
    c.append(f'<path d="M164 80 Q188 70 208 88 Q250 132 258 214 Q262 266 234 282 Q210 290 196 276 Q218 252 210 222 Q196 196 176 188 Q166 160 164 126 Z" fill="#F6F5F1" stroke="{GRIS}" stroke-width="1.4"/>')
    c.append(f'<path d="M132 168 Q90 176 52 196 M126 206 Q96 230 64 276 M168 152 Q214 190 238 278" fill="none" stroke="{GRIS}" stroke-width="1" opacity="0.6"/>')
    # tráquea con anillos y carina
    c.append(f'<path d="M144 22 L144 112 Q138 124 120 138 M156 22 L156 112 Q162 124 182 136" fill="none" stroke="{GRIS}" stroke-width="1.3"/>')
    for y in range(28, 110, 9):
        c.append(f'<line x1="144" y1="{y}" x2="156" y2="{y}" stroke="{GRIS}" stroke-width="0.9" opacity="0.6"/>')
    # corazón, aorta, vena cava superior, tronco pulmonar
    c.append(f'<path d="M140 174 Q118 192 120 226 Q126 260 162 268 Q200 272 218 246 Q226 212 200 186 Q176 166 140 174 Z" fill="#E6D8D3" stroke="{GRIS}" stroke-width="1.4"/>')
    c.append(f'<path d="M156 178 Q148 118 168 104 Q190 94 200 118 L200 150" fill="none" stroke="#B9A9A4" stroke-width="10"/>')
    c.append(f'<path d="M168 104 L164 84 M178 100 L180 82 M190 102 L196 86" stroke="#B9A9A4" stroke-width="4"/>')
    c.append(f'<path d="M134 96 L134 178" stroke="#A9B6BE" stroke-width="10"/><path d="M196 94 Q166 98 138 108" fill="none" stroke="#A9B6BE" stroke-width="6"/>')
    c.append(f'<path d="M170 188 Q178 164 196 158" fill="none" stroke="#C8B8B3" stroke-width="9"/>')
    # timo bilobulado: desde el polo inferior del tiroides hasta el pericardio, delante de los grandes vasos
    c.append(f'<path d="M146 84 Q139 92 139 112 Q131 140 123 176 Q117 204 132 214 Q146 216 150 200 L150 120 Q150 96 146 84 Z" fill="#EDB08C" fill-opacity="0.93" stroke="{NAR}" stroke-width="1.8"/>')
    c.append(f'<path d="M154 82 Q161 90 161 112 Q169 140 179 178 Q187 210 168 218 Q154 218 151 202 L151 120 Q151 96 154 82 Z" fill="#EDB08C" fill-opacity="0.93" stroke="{NAR}" stroke-width="1.8"/>')
    c.append(f'<path d="M139 128 Q144 126 149 130 M130 162 Q140 160 149 164 M126 192 Q138 190 149 194 M152 128 Q158 126 164 130 M152 162 Q162 160 172 164 M152 194 Q166 192 180 196" fill="none" stroke="{NAR}" stroke-width="0.9" opacity="0.6"/>')
    # diafragma
    c.append(f'<path d="M20 296 Q76 252 132 280 Q150 286 168 280 Q224 254 282 296" fill="none" stroke="{GRIS}" stroke-width="1.4"/>')
    c.append(f'<line x1="132" y1="200" x2="96" y2="320" stroke="{NAR}" stroke-width="1.2"/><circle cx="132" cy="200" r="3" fill="{NAR}"/>')
    c.append(T(96, 338, "timo", 18, 700, NAR, "middle"))
    # flecha con anticuerpos
    c.append(f'<path d="M176 146 Q290 80 392 122" fill="none" stroke="{NEG}" stroke-width="2"/><path d="M392 122 L378 122 M392 122 L386 109" stroke="{NEG}" stroke-width="2" fill="none"/>')
    for (x, y, r) in [(300, 100, -20), (330, 92, 15), (360, 100, -10)]:
        c.append(Y(x, y, r))
    c.append(T(330, 30, "anticuerpos anti-receptor", 15, 700, NAR, "middle"))
    # unión neuromuscular
    c.append(f'<path d="M470 30 L470 62 Q420 72 416 108 Q418 126 490 126 Q562 126 564 108 Q560 72 510 62 L510 30" fill="#F6F5F1" stroke="{GRIS}" stroke-width="1.5"/>')
    for (x, y) in [(448, 100), (470, 92), (492, 104), (514, 94), (534, 104)]:
        c.append(f'<circle cx="{x}" cy="{y}" r="6" fill="#fff" stroke="{GRIS}"/>')
    c.append(T(578, 80, "nervio", 15))
    d = "M396 168 " + " ".join(f"L{x} 168 L{x} 202 L{x+14} 202 L{x+14} 168" for x in range(420, 600, 44)) + " L620 168 L620 262 L396 262 Z"
    c.append(f'<path d="{d}" fill="#D9D7D0" fill-opacity="0.55" stroke="{GRIS}" stroke-width="1.5"/>')
    c.append(T(508, 242, "músculo", 15, anchor="middle"))
    for i, x in enumerate([402, 446, 490, 534, 578]):
        c.append(f'<rect x="{x}" y="158" width="11" height="11" fill="{AZ}"/>')
        if i in (1, 2, 4):
            c.append(Y(x + 5.5, 156))
    c.append(T(508, 338, "unión neuromuscular", 18, 700, NEG, "middle"))
    c.append(f'<rect x="586" y="212" width="11" height="11" fill="{AZ}"/>' + T(602, 222, "receptor", 13, c=AZ))
    return ('<svg viewBox="0 0 680 350" role="img" aria-label="Esquema: el timo participa en la producción de anticuerpos contra el receptor de acetilcolina, que se unen a los receptores de la unión neuromuscular" '
            f'style="width:100%;display:block;border:2px solid {NEG};background:#fff">{"".join(c)}</svg>')

def figura(sup4):
    # Ilustración aportada por David (6-dic-2026), sin título ni leyenda originales y con el fondo de la página (#F6F5F1)
    img = ('<picture><source srcset="/imgs/timo-miastenia.webp" type="image/webp">'
           '<img src="/imgs/timo-miastenia.jpg" width="1200" height="682" loading="lazy" '
           'alt="Ilustración: el timo, los anticuerpos contra el receptor de acetilcolina y la unión neuromuscular" '
           'style="width:100%;height:auto;display:block"></picture>')
    return ('      <figure style="margin:22px 0 6px;max-width:900px">\n        ' + img + '\n'
            '        <figcaption style="font-size:12.5px;color:#3A3A3A;margin-top:8px">El timo participa en la producción de anticuerpos contra el receptor de acetilcolina, que reducen los receptores funcionales de la unión neuromuscular' + sup4 + '.</figcaption>\n'
            '      </figure>\n')
