"""Gera Stories 1080x1920 a partir de stories/AAAA-MM-DD/spec.json.

Uso:  python3 tools/story.py stories/2026-12-06/spec.json
Saída: stories/2026-12-06/01.png, 02.png, ...

spec.json: {"date": "...", "stories": [ {...}, ... ]}  — cada item vira 1 Story.
Tipos:
  dica      kicker, title, body, icon            (dica rápida)
  mito      statement                            ("Mito ou verdade?" — a resposta vai no Story seguinte)
  resposta  verdict ("MITO"|"VERDADE"|"DEPENDE"), title, body
  numero    kicker, big, title, note
  pergunta  title, body                          (convite para responder no Direct)
  cta       title, body, button, link, arrow (texto do rodapé; "" remove)            (deixa espaço para o adesivo de link no centro-baixo)
Campos extras por item (usados no agendamento, não na arte): time ("09:00"), link (URL do adesivo).
"""
import json, os, sys, subprocess
sys.path.insert(0, os.path.dirname(__file__))
import weasyprint
from icons import svg

CSS = """
@page{size:1080px 1920px; margin:0}
*{box-sizing:border-box} body{margin:0}
.s{width:1080px;height:1920px;position:relative;overflow:hidden;page-break-after:always;font-family:Inter;color:#fff;background:#0E131A}
.cream{background:#F6F2EA;color:#0E131A}
.hd{position:absolute;left:90px;right:90px;top:210px;font:700 26px Inter;letter-spacing:5px;color:#C29A52}
.ft{position:absolute;left:90px;right:90px;bottom:250px;font:600 26px Inter;letter-spacing:3px;color:#8B929C}
.box{position:absolute;left:90px;right:90px}
.bar{width:100px;height:6px;background:#C29A52;margin-bottom:40px}
.k{font:700 30px Inter;letter-spacing:6px;color:#C29A52;margin-bottom:30px;text-transform:uppercase}
h1{font:700 100px/1.06 Lora;margin:0 0 40px}
h2{font:700 82px/1.1 Lora;margin:0 0 36px}
p{font-size:44px;line-height:1.45;margin:0;color:#D0D4DA}
.cream p{color:#323a46}
.big{font:700 170px/1 Lora;white-space:nowrap;color:#C29A52;margin:10px 0 30px}
.note{font-size:30px;color:#8B929C;margin-top:30px}
.verdict{display:inline-block;background:#C29A52;color:#0E131A;font:800 56px Inter;letter-spacing:6px;padding:22px 40px;margin-bottom:46px}
.verdict.mito{background:#A8452F;color:#fff}
.q{font:700 64px Lora;color:#C29A52;margin-bottom:30px}
.btn{background:#C29A52;color:#0E131A;padding:40px 46px;font:800 44px Inter;letter-spacing:3px;margin-top:60px;text-align:center}
.arrow{position:absolute;left:60px;right:60px;bottom:430px;text-align:center;font:700 30px Inter;letter-spacing:3px;color:#C29A52}
"""
H = '<div class="hd">@CONSTRUCAOFINANCIADA2024</div>'

def card(st):
    t = st["type"]
    if t == "dica":
        ic = svg(st.get("icon", "chaves"), 70, dark=True)
        return f'<div class="s">{H}<div class="box" style="top:380px">{ic}</div><div class="box" style="top:760px"><div class="bar"></div><div class="k">{st.get("kicker","Dica rápida")}</div><h2>{st["title"]}</h2><p>{st["body"]}</p></div></div>'
    if t == "mito":
        return f'<div class="s cream">{H}<div class="box" style="top:560px"><div class="k">Mito ou verdade?</div><h1>“{st["statement"]}”</h1><p>Pense na sua resposta… ela está no próximo Story. 👉</p></div></div>'
    if t == "resposta":
        v = st["verdict"].upper(); cls = "mito" if v == "MITO" else ""
        return f'<div class="s">{H}<div class="box" style="top:560px"><div class="verdict {cls}">{v}</div><h2>{st["title"]}</h2><p>{st["body"]}</p></div></div>'
    if t == "numero":
        note = f'<p class="note">{st["note"]}</p>' if st.get("note") else ''
        return f'<div class="s cream">{H}<div class="box" style="top:500px"><div class="bar"></div><div class="k">{st.get("kicker","")}</div><div class="big">{st["big"]}</div><h2>{st["title"]}</h2>{note}</div></div>'
    if t == "pergunta":
        return f'<div class="s">{H}<div class="box" style="top:560px"><div class="q">?</div><h2>{st["title"]}</h2><p>{st.get("body","Me responda no Direct. 📩")}</p></div></div>'
    if t == "cta":
        a = st.get("arrow", "↓ TOQUE NO LINK OU ACESSE PELO LINK DA BIO ↓")
        arrow = f'<div class="arrow">{a}</div>' if a else ''
        return f'<div class="s">{H}<div class="box" style="top:380px"><div class="bar"></div><h1>{st["title"]}</h1><p>{st.get("body","")}</p><div class="btn">{st.get("button","TOQUE NO LINK")}</div></div>{arrow}</div>'
    raise ValueError("tipo desconhecido: " + t)

def main(spec_path):
    spec = json.load(open(spec_path, encoding="utf-8"))
    out = os.path.dirname(os.path.abspath(spec_path))
    items = spec["stories"]
    html = f'<html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{"".join(card(x) for x in items)}</body></html>'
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
