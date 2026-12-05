# Cenas ilustradas da evolução da obra (viewBox 0 0 240 150). Elementos da etapa atual em dourado.
INK = "#0E131A"; GOLD = "#C29A52"; GL = "#F1E3C6"; SKY = "#EEF1F4"; GRAY = "#B9BEC6"; W = "#FFFFFF"
GROUND = 118

def scene(stage):
    c = lambda st: GOLD if st == stage else INK      # cor de traço
    fill_new = lambda st: GL if st == stage else W
    o = []
    o.append(f'<rect x="0" y="0" width="240" height="150" fill="{SKY}"/>')
    o.append(f'<circle cx="205" cy="26" r="11" fill="{W}"/>')
    # solo
    o.append(f'<rect x="0" y="{GROUND}" width="240" height="32" fill="#E4DDD0"/>')
    o.append(f'<path d="M0 {GROUND} L240 {GROUND}" stroke="{INK}" stroke-width="1.4"/>')
    L, R, TOP = 50, 190, 60   # corpo da casa

    # ---- 1. preparação e fundação
    if stage == 1:
        for x in (44, 196):
            o.append(f'<path d="M{x} {GROUND} L{x} {GROUND-16}" stroke="{INK}" stroke-width="2"/>')
        o.append(f'<path d="M40 {GROUND-12} L200 {GROUND-12}" stroke="{GOLD}" stroke-width=".8" stroke-dasharray="3 2"/>')
        o.append(f'<path d="M14 {GROUND} Q24 {GROUND-14} 36 {GROUND}" fill="#CFC5B2" stroke="{INK}" stroke-width="1"/>')
    for x in (L, 120, R):
        o.append(f'<rect x="{x-6}" y="{GROUND+4}" width="12" height="14" fill="{fill_new(1)}" stroke="{c(1)}" stroke-width="1.4"/>')
    o.append(f'<rect x="{L-4}" y="{GROUND-6}" width="{R-L+8}" height="8" fill="{fill_new(1)}" stroke="{c(1)}" stroke-width="1.4"/>')
    if stage == 1:
        for x in (L, 120, R):
            o.append(f'<path d="M{x-2} {GROUND-6} L{x-2} {GROUND-22} M{x+2} {GROUND-6} L{x+2} {GROUND-22}" stroke="{GOLD}" stroke-width="1"/>')
        return wrap(o)

    # ---- 2. estrutura e paredes
    wall_fill = W
    if stage >= 6: wall_fill = "#FBF8F2"
    if stage >= 7: wall_fill = GL if stage == 7 else "#F3E7CF"
    o.append(f'<rect x="{L}" y="{TOP}" width="{R-L}" height="{GROUND-6-TOP}" fill="{wall_fill}"/>')
    if stage <= 5:  # tijolos aparentes
        col = GOLD if stage == 2 else GRAY
        for i, y in enumerate(range(TOP + 6, GROUND - 6, 6)):
            o.append(f'<path d="M{L} {y} L{R} {y}" stroke="{col}" stroke-width=".7"/>')
            off = 0 if i % 2 else 6
            for x in range(L + off, R, 12):
                o.append(f'<path d="M{x} {y-6} L{x} {y}" stroke="{col}" stroke-width=".5"/>')
    for x in (L, 120, R):
        o.append(f'<rect x="{x-3}" y="{TOP}" width="6" height="{GROUND-6-TOP}" fill="{fill_new(2)}" stroke="{c(2)}" stroke-width="1.2"/>')
    o.append(f'<rect x="{L-3}" y="{TOP-5}" width="{R-L+6}" height="6" fill="{fill_new(2)}" stroke="{c(2)}" stroke-width="1.2"/>')
    # vãos de porta e janelas
    win = [(66, 74, 26, 20), (150, 74, 26, 20)]; door = (104, 82, 16, 30)
    for (x, y, w, h) in win:
        o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{SKY if stage<5 else "#DCE6EE"}" stroke="{INK}" stroke-width="1"/>')
    o.append(f'<rect x="{door[0]}" y="{door[1]}" width="{door[2]}" height="{door[3]}" fill="{SKY if stage<5 else "#8A6A3A"}" stroke="{INK}" stroke-width="1"/>')
    o.append(f'<path d="M{L} {GROUND-6} L{R} {GROUND-6}" stroke="{INK}" stroke-width="1.2"/>')
    if stage == 2:  # andaime
        for x in (34, 206):
            o.append(f'<path d="M{x} {GROUND} L{x} {TOP-8} M{x+8} {GROUND} L{x+8} {TOP-8}" stroke="{INK}" stroke-width="1"/>')
            for y in range(TOP, GROUND, 14):
                o.append(f'<path d="M{x} {y} L{x+8} {y+14}" stroke="{INK}" stroke-width=".6"/>')
        return wrap(o)

    # ---- 3. cobertura
    o.append(f'<path d="M{L-14} {TOP-4} L120 22 L{R+14} {TOP-4} Z" fill="{GL if stage==3 else "#D9C4A0"}" stroke="{c(3)}" stroke-width="1.6" stroke-linejoin="round"/>')
    for k in range(1, 5):
        y = TOP - 4 - k * 7.6; dx = (R + 14 - 120) * (1 - k * 7.6 / (TOP - 4 - 22))
        o.append(f'<path d="M{120-dx:.1f} {y:.1f} L{120+dx:.1f} {y:.1f}" stroke="{c(3)}" stroke-width=".6" opacity=".7"/>')
    if stage == 3:
        return wrap(o)

    # ---- 4. instalações
    if stage == 4:
        o.append(f'<path d="M58 {TOP+4} L58 {GROUND-10} M58 {TOP+4} L96 {TOP+4} L96 {TOP+30}" stroke="{GOLD}" stroke-width="1.6" fill="none"/>')
        o.append(f'<path d="M134 {TOP+6} L180 {TOP+6} M140 {TOP+6} L140 {GROUND-12} M172 {TOP+6} L172 {TOP+22}" stroke="#4F7FA8" stroke-width="2" fill="none"/>')
        for (x, y) in ((96, TOP + 32), (58, GROUND - 12)):
            o.append(f'<rect x="{x-3}" y="{y-3}" width="6" height="6" fill="{GOLD}"/>')
        o.append(f'<rect x="168" y="38" width="20" height="14" rx="2" fill="#7FA6C8" stroke="{INK}" stroke-width="1"/>')
        o.append(f'<path d="M178 52 L178 {TOP}" stroke="#4F7FA8" stroke-width="2"/>')
        return wrap(o)

    # ---- 5. esquadrias
    sc = c(5)
    for (x, y, w, h) in win:
        o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="{sc}" stroke-width="2"/>')
        o.append(f'<path d="M{x+w/2} {y} L{x+w/2} {y+h}" stroke="{sc}" stroke-width="1.2"/>')
    o.append(f'<rect x="{door[0]}" y="{door[1]}" width="{door[2]}" height="{door[3]}" fill="none" stroke="{sc}" stroke-width="2"/>')
    o.append(f'<circle cx="{door[0]+12}" cy="{door[1]+16}" r="1.3" fill="{sc}"/>')
    if stage == 5:
        return wrap(o)

    # ---- 6. revestimentos e pisos
    fc = c(6)
    o.append(f'<rect x="{L-8}" y="{GROUND-6}" width="{R-L+16}" height="6" fill="{GL if stage==6 else "#D8D2C6"}" stroke="{fc}" stroke-width="1.2"/>')
    for x in range(L - 8, R + 8, 10):
        o.append(f'<path d="M{x} {GROUND-6} L{x} {GROUND}" stroke="{fc}" stroke-width=".6"/>')
    if stage == 6:
        o.append(f'<path d="M{L+4} {TOP+3} L{R-4} {TOP+3}" stroke="{GOLD}" stroke-width="1" stroke-dasharray="4 2"/>')
        o.append(f'<path d="M30 {GROUND} L44 {GROUND-20} M30 {GROUND-20} L38 {GROUND-20}" stroke="{INK}" stroke-width="1.2"/>')
        return wrap(o)

    # ---- 7. pintura e acabamentos
    o.append(f'<circle cx="120" cy="{TOP+10}" r="3" fill="{GOLD if stage==7 else INK}"/>')
    o.append(f'<path d="M120 {TOP+1} L120 {TOP+7}" stroke="{INK}" stroke-width=".8"/>')
    if stage == 7:
        o.append(f'<path d="M206 {GROUND} L206 {GROUND-34}" stroke="{INK}" stroke-width="1.4"/><rect x="200" y="{GROUND-44}" width="12" height="10" rx="1" fill="{GOLD}" stroke="{INK}" stroke-width="1"/>')
        return wrap(o)

    # ---- 8. área externa e entrega
    o.append(f'<rect x="0" y="{GROUND}" width="240" height="6" fill="#B8C9A4"/>')
    o.append(f'<path d="M104 {GROUND} L96 150 L128 150 L120 {GROUND} Z" fill="#E4DDD0" stroke="{GOLD}" stroke-width="1"/>')
    o.append(f'<path d="M24 {GROUND} L24 {GROUND-20}" stroke="{INK}" stroke-width="2"/><circle cx="24" cy="{GROUND-28}" r="12" fill="#9DB58A" stroke="{INK}" stroke-width="1.2"/>')
    for x in range(198, 238, 6):
        o.append(f'<path d="M{x} {GROUND} L{x} {GROUND-12}" stroke="{GOLD}" stroke-width="1.4"/>')
    o.append(f'<path d="M196 {GROUND-8} L238 {GROUND-8}" stroke="{GOLD}" stroke-width="1.4"/>')
    o.append(f'<circle cx="210" cy="30" r="13" fill="{GOLD}"/><path d="M204 30 L208.5 34.5 L216 26" stroke="{W}" stroke-width="2.6" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
    return wrap(o)

def wrap(o, w_mm=58):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 240 150" style="width:{w_mm}mm;height:{w_mm*150/240:.1f}mm;display:block">'
            + ''.join(o) + '</svg>')

STAGES = [
 ('Preparação e fundação', '8% a 12%', 10,
  'O terreno é limpo e marcado. Depois são feitas as fundações: a base de concreto e aço, enterrada no chão, que vai segurar toda a casa.',
  'a marcação da casa no terreno, as sapatas ou estacas e as vigas baldrame (as vigas no nível do chão).'),
 ('Estrutura e paredes', '20% a 25%', 32,
  'Sobem os pilares e as vigas (o "esqueleto" da casa) e as paredes de tijolo ou bloco. Aqui a casa começa a ganhar forma.',
  'pilares, vigas e laje prontos e as paredes levantadas, com os vãos de portas e janelas.'),
 ('Telhado', '8% a 12%', 42,
  'Estrutura do telhado, telhas e impermeabilização. Com o telhado pronto, a casa fica protegida da chuva.',
  'a estrutura (madeira ou metal) e as telhas instaladas, além das calhas e da impermeabilização previstas.'),
 ('Instalações', '12% a 16%', 56,
  'Passam por dentro das paredes os canos de água e esgoto e os conduítes da parte elétrica. É feito antes do reboco.',
  'tubulações de água e esgoto e conduítes elétricos embutidos, caixas de luz e caixa d\'água.'),
 ('Portas e janelas', '6% a 10%', 64,
  'São instaladas as esquadrias: janelas, portas, portões e vidros.',
  'as janelas e portas colocadas nos vãos, conforme o memorial descritivo.'),
 ('Reboco, pisos e forro', '15% a 20%', 82,
  'As paredes recebem reboco, o chão recebe contrapiso e piso, e o teto ganha forro. A casa deixa de ser "tijolo aparente".',
  'paredes rebocadas, pisos e revestimentos assentados e forros instalados.'),
 ('Pintura e acabamentos', '8% a 12%', 92,
  'Pintura, louças (vaso, pia), metais (torneiras, chuveiros), tomadas, interruptores e luminárias.',
  'a pintura feita e os acabamentos instalados: louças, metais e parte elétrica finalizada.'),
 ('Área externa e entrega', '5% a 8%', 100,
  'Muros, calçada, portão e limpeza final. Com a obra 100% pronta, você pede o habite-se e registra a construção no cartório.',
  'a obra concluída conforme o projeto. Depois vêm o habite-se e a averbação na matrícula.'),
]

def stage_html(i):
    t, pct, acc, txt, banco = STAGES[i]
    return f'''<div class="ostage"><div class="oimg">{scene(i+1)}<div class="obar"><div style="width:{acc}%"></div></div><div class="oacc">Obra acumulada: ~{acc}%</div></div>
<div class="otx"><div class="on">ETAPA {i+1} · {pct} DO CUSTO DA OBRA</div><h4>{t}</h4><p>{txt}</p>
<div class="obanco"><b>Na vistoria, o banco confere:</b> {banco}</div></div></div>'''
