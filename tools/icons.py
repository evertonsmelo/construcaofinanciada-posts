# Ilustrações vetoriais originais (viewBox 0 0 120 120), retornam o conteúdo interno do SVG.
INK = "#0E131A"; GOLD = "#C29A52"; GL = "#F1E3C6"; CREAM = "#F6F2EA"; W = "#FFFFFF"

def pal(dark):
    # stroke, fill claro, destaque
    return (GOLD, "#1A2230", GOLD) if dark else (INK, W, GOLD)

def calc(d=False):
    s, f, g = pal(d)
    return f'''<rect x="32" y="16" width="56" height="88" rx="7" fill="{f}" stroke="{s}" stroke-width="3"/>
<rect x="40" y="25" width="40" height="18" rx="2" fill="{g}"/>
<text x="76" y="39" text-anchor="end" font-family="Inter" font-weight="700" font-size="11" fill="{INK}">R$</text>
''' + "".join(f'<rect x="{40+c*14}" y="{52+r*13}" width="10" height="9" rx="2" fill="{g if (r==3 and c==2) else "none"}" stroke="{s}" stroke-width="2"/>' for r in range(4) for c in range(3))

def credito(d=False):
    s, f, g = pal(d)
    return f'''<circle cx="52" cy="40" r="15" fill="{f}" stroke="{s}" stroke-width="3"/>
<path d="M24 98 Q24 64 52 64 Q80 64 80 98 Z" fill="{f}" stroke="{s}" stroke-width="3" stroke-linejoin="round"/>
<circle cx="86" cy="80" r="17" fill="{g}"/>
<path d="M78 80 L84 86 L95 74" fill="none" stroke="{W}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'''

def terreno(d=False):
    s, f, g = pal(d)
    return f'''<polygon points="10,84 58,64 110,78 62,102" fill="{f}" stroke="{s}" stroke-width="3" stroke-linejoin="round"/>
<path d="M10 84 L10 90 M62 102 L62 108 M110 78 L110 84" stroke="{s}" stroke-width="3"/>
<path d="M58 72 L58 22" stroke="{s}" stroke-width="3" stroke-linecap="round"/>
<path d="M58 24 L84 32 L58 41 Z" fill="{g}"/>
<circle cx="27" cy="58" r="10" fill="none" stroke="{s}" stroke-width="2.5"/><path d="M27 68 L27 80" stroke="{s}" stroke-width="2.5"/>
<path d="M36 84 L84 84" stroke="{g}" stroke-width="2" stroke-dasharray="4 4"/>'''

def projeto(d=False):
    s, f, g = pal(d)
    return f'''<rect x="14" y="22" width="80" height="66" rx="3" fill="{f}" stroke="{s}" stroke-width="3"/>
<path d="M30 74 L30 52 L54 36 L78 52 L78 74 Z" fill="none" stroke="{g}" stroke-width="3" stroke-linejoin="round"/>
<rect x="48" y="58" width="12" height="16" fill="none" stroke="{g}" stroke-width="2.5"/>
<path d="M22 82 L86 82" stroke="{s}" stroke-width="1.5" stroke-dasharray="3 3"/>
<path d="M86 104 L110 50 L118 54 L94 108 L84 112 Z" fill="{g}" stroke="{s}" stroke-width="2.5" stroke-linejoin="round"/>'''

def banco(d=False):
    s, f, g = pal(d)
    cols = "".join(f'<rect x="{26+i*16}" y="48" width="8" height="34" fill="{f}" stroke="{s}" stroke-width="2.5"/>' for i in range(4))
    return f'''<path d="M16 44 L58 20 L100 44 Z" fill="{f}" stroke="{s}" stroke-width="3" stroke-linejoin="round"/>
{cols}<rect x="16" y="82" width="84" height="10" fill="{f}" stroke="{s}" stroke-width="3"/>
<circle cx="88" cy="88" r="16" fill="{g}" stroke="{s}" stroke-width="3"/><circle cx="88" cy="88" r="9" fill="{W}"/>
<path d="M100 100 L112 112" stroke="{s}" stroke-width="5" stroke-linecap="round"/>'''

def contrato(d=False):
    s, f, g = pal(d)
    lines = "".join(f'<path d="M36 {34+i*10} L76 {34+i*10}" stroke="{s}" stroke-width="2.5" stroke-linecap="round" opacity=".55"/>' for i in range(4))
    return f'''<path d="M26 14 L76 14 L90 28 L90 104 L26 104 Z" fill="{f}" stroke="{s}" stroke-width="3" stroke-linejoin="round"/>
<path d="M76 14 L76 28 L90 28" fill="none" stroke="{s}" stroke-width="3" stroke-linejoin="round"/>{lines}
<path d="M36 88 Q44 76 50 88 T64 86 T76 84" fill="none" stroke="{g}" stroke-width="3" stroke-linecap="round"/>
<path d="M78 98 L106 62 L114 68 L86 104 L76 108 Z" fill="{g}" stroke="{s}" stroke-width="2.5" stroke-linejoin="round"/>'''

def obra(d=False):
    s, f, g = pal(d)
    bricks = "".join(f'<path d="M16 {78+i*8} L64 {78+i*8}" stroke="{s}" stroke-width="1.5" opacity=".5"/>' for i in range(3))
    return f'''<path d="M90 106 L90 18 M90 22 L40 22 M90 22 L112 22 M90 30 L112 22" stroke="{s}" stroke-width="3" stroke-linecap="round"/>
<path d="M84 106 L96 106" stroke="{s}" stroke-width="4" stroke-linecap="round"/>
<path d="M48 22 L48 44" stroke="{s}" stroke-width="2"/><rect x="40" y="44" width="16" height="10" fill="{g}"/>
<rect x="14" y="70" width="52" height="36" fill="{f}" stroke="{s}" stroke-width="3"/>{bricks}
<path d="M10 106 L74 106" stroke="{s}" stroke-width="3" stroke-linecap="round"/>
<path d="M66 70 L66 58 M14 70 L14 60" stroke="{s}" stroke-width="3" stroke-dasharray="4 3"/>'''

def chaves(d=False):
    s, f, g = pal(d)
    return f'''<path d="M14 58 L52 26 L90 58" fill="none" stroke="{s}" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>
<path d="M22 52 L22 98 L82 98 L82 52" fill="{f}" stroke="{s}" stroke-width="3" stroke-linejoin="round"/>
<rect x="44" y="70" width="16" height="28" fill="none" stroke="{s}" stroke-width="2.5"/>
<circle cx="88" cy="84" r="13" fill="{g}" stroke="{s}" stroke-width="3"/><circle cx="88" cy="84" r="5" fill="{W}"/>
<path d="M78 92 L58 112 M66 104 L71 109 M62 108 L66 112" stroke="{s}" stroke-width="3.5" stroke-linecap="round"/>'''

def dinheiro(d=False):
    s, f, g = pal(d)
    coins = "".join(f'<ellipse cx="40" cy="{96-i*9}" rx="22" ry="7" fill="{g}" stroke="{s}" stroke-width="2.5"/>' for i in range(5))
    coins2 = "".join(f'<ellipse cx="82" cy="{96-i*9}" rx="22" ry="7" fill="{g}" stroke="{s}" stroke-width="2.5"/>' for i in range(3))
    return f'''{coins}{coins2}<path d="M70 30 L96 30 L96 54" fill="none" stroke="{s}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M64 60 L96 30" stroke="{s}" stroke-width="3" stroke-linecap="round"/>'''

def docs(d=False):
    s, f, g = pal(d)
    rows = ""
    for i in range(3):
        y = 44 + i * 18
        rows += f'<rect x="34" y="{y}" width="10" height="10" rx="2" fill="{g if i<2 else "none"}" stroke="{s}" stroke-width="2.5"/>'
        rows += f'<path d="M52 {y+5} L84 {y+5}" stroke="{s}" stroke-width="2.5" stroke-linecap="round" opacity=".6"/>'
    return f'''<rect x="22" y="20" width="76" height="90" rx="5" fill="{f}" stroke="{s}" stroke-width="3"/>
<rect x="44" y="12" width="32" height="16" rx="4" fill="{g}" stroke="{s}" stroke-width="3"/>{rows}'''

def alerta(d=False):
    s, f, g = pal(d)
    return f'''<path d="M60 14 L110 102 L10 102 Z" fill="{f}" stroke="{s}" stroke-width="3.5" stroke-linejoin="round"/>
<path d="M60 44 L60 72" stroke="{g}" stroke-width="8" stroke-linecap="round"/><circle cx="60" cy="88" r="5" fill="{g}"/>'''

def duvida(d=False):
    s, f, g = pal(d)
    return f'''<path d="M12 22 L80 22 Q86 22 86 28 L86 64 Q86 70 80 70 L36 70 L22 84 L24 70 L18 70 Q12 70 12 64 Z" fill="{f}" stroke="{s}" stroke-width="3" stroke-linejoin="round"/>
<text x="49" y="60" text-anchor="middle" font-family="Lora" font-weight="700" font-size="38" fill="{g}">?</text>
<path d="M94 50 L104 50 Q110 50 110 56 L110 88 Q110 94 104 94 L100 94 L102 106 L88 94 L62 94 Q56 94 56 88 L56 80" fill="{g}" stroke="{s}" stroke-width="3" stroke-linejoin="round"/>'''

def ferramentas(d=False):
    s, f, g = pal(d)
    return f'''<rect x="16" y="30" width="62" height="78" rx="4" fill="{f}" stroke="{s}" stroke-width="3"/>
''' + "".join(f'<path d="M26 {48+i*14} L68 {48+i*14}" stroke="{s}" stroke-width="2" opacity=".5"/>' for i in range(4)) + f'''
<rect x="70" y="12" width="14" height="96" rx="2" transform="rotate(20 77 60)" fill="{g}" stroke="{s}" stroke-width="2.5"/>'''

def livro(d=False):
    s, f, g = pal(d)
    return f'''<path d="M60 30 Q38 18 14 24 L14 96 Q38 90 60 102 Z" fill="{f}" stroke="{s}" stroke-width="3" stroke-linejoin="round"/>
<path d="M60 30 Q82 18 106 24 L106 96 Q82 90 60 102 Z" fill="{g}" stroke="{s}" stroke-width="3" stroke-linejoin="round"/>
<path d="M24 44 Q38 40 50 46 M24 58 Q38 54 50 60 M24 72 Q38 68 50 74" stroke="{s}" stroke-width="2" fill="none" opacity=".5"/>'''

ICONS = dict(calc=calc, credito=credito, terreno=terreno, projeto=projeto, banco=banco, contrato=contrato,
             obra=obra, chaves=chaves, dinheiro=dinheiro, docs=docs, alerta=alerta, duvida=duvida,
             ferramentas=ferramentas, livro=livro)

def svg(name, size_mm=30, dark=False, bg=True):
    inner = ICONS[name](dark)
    back = ""
    if bg:
        back = f'<circle cx="60" cy="60" r="58" fill="{"#151C27" if dark else GL}"/>'
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 120" '
            f'style="width:{size_mm}mm;height:{size_mm}mm;display:block">{back}{inner}</svg>')

def g(name, x, y, size, dark=False, bg=True):
    """Ícone posicionado dentro de um SVG maior (coordenadas do SVG pai)."""
    k = size / 120
    back = f'<circle cx="60" cy="60" r="58" fill="{"#151C27" if dark else GL}"/>' if bg else ""
    return f'<g transform="translate({x} {y}) scale({k})">{back}{ICONS[name](dark)}</g>'
