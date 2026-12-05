"""Gera as artes 1080x1350 de um post a partir de um spec.json.

Uso:  python3 tools/render.py posts/2026-12-08/spec.json
Saída: posts/2026-12-08/01.png, 02.png, ...

Tipos de slide (campo "type"):
  capa      kicker, title, em (trecho dourado em itálico), icon, foot
  texto     kicker, title, body                    (fundo claro)
  cards     kicker, items:[{icon,title,text}]  (2 ou 3 itens; fundo claro)
  destaque  num, kicker, title, fix             (ex.: erro + "Faça assim")
  numero    kicker, title, body, big, note        (um número grande em destaque)
  obra      stage (1-8), title, body              (ilustração da etapa da obra)
  checklist kicker, title, items:[texto]
  cta       title, body, cta, sub                  (fundo escuro, chamada final)
Ícones disponíveis: calc credito terreno projeto banco contrato obra chaves
                    dinheiro docs alerta duvida ferramentas livro
"""
import json, os, sys, subprocess
sys.path.insert(0, os.path.dirname(__file__))
import weasyprint
from icons import svg
import obra

HANDLE = "@CONSTRUCAOFINANCIADA2024"
CSS = """
@page{size:1080px 1350px; margin:0}
*{box-sizing:border-box} body{margin:0}
.s{width:1080px;height:1350px;position:relative;overflow:hidden;page-break-after:always;font-family:Inter;color:#0E131A}
.dark{background:#0E131A;color:#fff} .cream{background:#F6F2EA}
.top{position:absolute;left:90px;right:90px;top:80px;display:flex;justify-content:space-between;font:700 22px Inter;letter-spacing:4px}
.top .h{color:#C29A52} .dark .top .p{color:#8B929C} .cream .top .p{color:#5E6673}
.bar{width:90px;height:5px;background:#C29A52;margin-bottom:34px}
.k{font:700 26px Inter;letter-spacing:5px;color:#C29A52;margin-bottom:26px;text-transform:uppercase}
h1{font:700 92px/1.04 Lora;margin:0} h1 em{color:#C29A52}
h2{font:700 72px/1.1 Lora;margin:0 0 28px}
p{font-size:36px;line-height:1.45;margin:0 0 24px}
.dark p{color:#D0D4DA} .cream p{color:#323a46}
.box{position:absolute;left:90px;right:90px}
.swipe{position:absolute;right:90px;bottom:80px;font:700 24px Inter;letter-spacing:4px;color:#C29A52}
.foot{position:absolute;left:90px;bottom:80px;font:600 22px Inter;letter-spacing:2px;color:#8B929C}
.step{display:flex;gap:40px;align-items:center;background:#fff;padding:56px 50px;margin-bottom:44px;border-left:8px solid #C29A52}
.step h3{font:700 56px Lora;margin:0 0 14px}
.step p{font-size:34px;line-height:1.42;margin:0}
.bignum{font:700 220px/1 Lora;color:#C29A52;opacity:.25;position:absolute;right:70px;top:150px}
.fix{background:#FBF3E2;padding:40px 44px;margin-top:50px;font-size:38px;line-height:1.4;color:#262d38}
.fix b{color:#0E131A}
.big{font:700 150px/1 Lora;color:#C29A52;margin:30px 0 30px}
.note{font-size:26px;color:#5E6673}
.cta{background:#C29A52;color:#0E131A;padding:34px 40px;font:800 34px Inter;letter-spacing:2px;margin-top:50px}
.cta small{display:block;font:500 26px Inter;letter-spacing:0;margin-top:8px}
.chk{list-style:none;padding:0;margin:0}
.chk li{position:relative;padding:26px 0 26px 80px;border-bottom:2px solid #E4DDD0;font-size:36px;line-height:1.35}
.chk li::before{content:"";position:absolute;left:0;top:28px;width:44px;height:44px;border:4px solid #0E131A;background:#fff}
.obraimg svg{width:900px !important;height:562px !important}
"""

def top(i, n):
    return f'<div class="top"><span class="h">{HANDLE}</span><span class="p">{i}/{n}</span></div>' if n > 1 else f'<div class="top"><span class="h">{HANDLE}</span></div>'

def slide(s, i, n):
    t = s["type"]; sw = '<div class="swipe">ARRASTE →</div>' if i < n else ''
    if t == "capa":
        em = f'<br><em>{s["em"]}</em>' if s.get("em") else ''
        foot = f'<div class="foot">{s["foot"]}</div>' if s.get("foot") else ''
        return f'''<div class="s dark">{top(i,n)}<div class="box" style="top:250px">{svg(s.get("icon","chaves"),78,dark=True)}</div>
<div class="box" style="top:640px"><div class="bar"></div><div class="k">{s.get("kicker","TERRENO + CONSTRUÇÃO")}</div><h1>{s["title"]}{em}</h1></div>{foot}{sw}</div>'''
    if t == "texto":
        body = ''.join(f'<p>{x}</p>' for x in (s["body"] if isinstance(s["body"], list) else [s["body"]]))
        return f'''<div class="s cream">{top(i,n)}<div class="box" style="top:300px"><div class="bar"></div><div class="k">{s.get("kicker","")}</div><h2>{s["title"]}</h2>{body}</div>{sw}</div>'''
    if t == "cards":
        b = ''.join(f'<div class="step"><div>{svg(c["icon"],56)}</div><div><h3>{c["title"]}</h3><p>{c["text"]}</p></div></div>' for c in s["items"])
        return f'''<div class="s cream">{top(i,n)}<div class="box" style="top:200px"><div class="k">{s.get("kicker","")}</div>{b}</div>{sw}</div>'''
    if t == "destaque":
        return f'''<div class="s cream">{top(i,n)}<div class="bignum">{s.get("num","")}</div><div class="box" style="top:470px"><div class="k">{s.get("kicker","")}</div><h2>{s["title"]}</h2><div class="fix"><b>{s.get("fixlabel","Faça assim:")}</b> {s["fix"]}</div></div>{sw}</div>'''
    if t == "numero":
        note = f'<p class="note">{s["note"]}</p>' if s.get("note") else ''
        return f'''<div class="s cream">{top(i,n)}<div class="box" style="top:260px"><div class="bar"></div><div class="k">{s.get("kicker","")}</div><h2>{s["title"]}</h2><div class="big">{s["big"]}</div><p>{s.get("body","")}</p>{note}</div>{sw}</div>'''
    if t == "obra":
        return f'''<div class="s cream">{top(i,n)}<div class="box obraimg" style="top:200px">{obra.scene(int(s["stage"]))}</div><div class="box" style="top:830px"><div class="k">ETAPA {s["stage"]} DA OBRA</div><h2>{s["title"]}</h2><p>{s["body"]}</p></div>{sw}</div>'''
    if t == "checklist":
        li = ''.join(f'<li>{x}</li>' for x in s["items"])
        return f'''<div class="s cream">{top(i,n)}<div class="box" style="top:220px"><div class="k">{s.get("kicker","")}</div><h2>{s["title"]}</h2><ul class="chk">{li}</ul></div>{sw}</div>'''
    if t == "cta":
        return f'''<div class="s dark">{top(i,n)}<div class="box" style="top:300px"><div class="bar"></div><h2>{s["title"]}</h2><p>{s.get("body","")}</p><div class="cta">{s.get("cta","LINK NA BIO")}<small>{s.get("sub","Salve este post para consultar depois.")}</small></div></div></div>'''
    raise ValueError("tipo desconhecido: " + t)

def main(spec_path):
    spec = json.load(open(spec_path, encoding="utf-8"))
    out = os.path.dirname(os.path.abspath(spec_path))
    slides = spec["slides"]; n = len(slides)
    html = f'<html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{"".join(slide(s,i+1,n) for i,s in enumerate(slides))}</body></html>'
    pdf = os.path.join(out, "_render.pdf")
    weasyprint.HTML(string=html).write_pdf(pdf)
    subprocess.run(["pdftoppm", "-r", "96", "-png", pdf, os.path.join(out, "s")], check=True)
    os.remove(pdf)
    files = sorted(f for f in os.listdir(out) if f.startswith("s-") and f.endswith(".png"))
    for k, f in enumerate(files, 1):
        os.replace(os.path.join(out, f), os.path.join(out, f"{k:02d}.png"))
    print("\n".join(os.path.join(out, f"{k:02d}.png") for k in range(1, len(files) + 1)))

if __name__ == "__main__":
    main(sys.argv[1])
