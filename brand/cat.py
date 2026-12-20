"""Рыжий кот Bosogram: иконка, мелкий вариант, надпись, кот для сайта.  .venv/bin/python cat.py, потом ./export.sh
Зрачок = полоса прокрутки, полоски на лбу = строки переписки, край = край экрана."""
import math, pathlib, re
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

H = pathlib.Path(__file__).parent; I = H / "icon"; I.mkdir(exist_ok=True)
FUR, SHADE, STRIPE, CREAM, EYE, INK = "#ff8f2e", "#f27a14", "#c94e05", "#fff1e2", "#e4ffb0", "#14181a"
G1, G2 = "#17605f", "#0c3d3f"
HEAD = "M-76 8C-78 -24 -75 -58 -68 -86C-65 -97 -55 -99 -47 -91L-25 -68C-9 -72 9 -72 25 -68L47 -91C55 -99 65 -97 68 -86C75 -58 78 -24 76 8C76 46 42 66 0 66C-42 66 -76 46 -76 8Z"
EARS = "M-60 -74C-61 -60 -62 -50 -61 -40C-54 -50 -46 -56 -37 -60L-54 -77C-57 -80 -60 -79 -60 -74ZM60 -74C61 -60 62 -50 61 -40C54 -50 46 -56 37 -60L54 -77C57 -80 60 -79 60 -74Z"
NOSE = "M-8 23H8C11 23 12 26 10 28L3 35C1 37 -1 37 -3 35L-10 28C-12 26 -11 23 -8 23Z"


def squircle(cx, cy, r, n=5, k=180):
    p = []
    for i in range(k):
        t = 2 * math.pi * i / k; c, s = math.cos(t), math.sin(t)
        p.append(f"{cx + r * math.copysign(abs(c) ** (2 / n), c):.1f} {cy + r * math.copysign(abs(s) ** (2 / n), s):.1f}")
    return "M" + "L".join(p) + "Z"


def rr(x, y, w, h, f): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{min(w, h) / 2}" fill="{f}"/>'


def head(i, small=False):
    r = 24 if small else 21; w = 15 if small else 12; h = 38 if small else 36; e = 34 if small else 33
    marks = rr(-7, -70, 14, 36, STRIPE) + (rr(-31, -64, 13, 25, STRIPE) + rr(18, -64, 13, 25, STRIPE) if small else rr(-28.5, -63, 12, 25, STRIPE) + rr(16.5, -63, 12, 25, STRIPE))
    cheeks = "" if small else "".join(rr(x, y, 24, 9, STRIPE) for x, y in ((-86, 4), (-84, 21), (62, 4), (60, 21)))
    mouth = "" if small else '<path d="M0 36C0 45 -12 47 -16 41M0 36C0 45 12 47 16 41" fill="none" stroke="#8a3f1e" stroke-width="4" stroke-linecap="round"/>'
    return (f'<clipPath id="{i}"><path d="{HEAD}"/></clipPath><path d="{HEAD}" fill="{FUR}"/><g clip-path="url(#{i})"><path d="M44 -100C62 -50 66 20 30 70H90V-100Z" fill="{SHADE}"/>{cheeks}</g>'
            f'<path d="{EARS}" fill="#ffd0b0"/>{marks}<ellipse cx="-14" cy="38" rx="21" ry="17" fill="{CREAM}"/><ellipse cx="14" cy="38" rx="21" ry="17" fill="{CREAM}"/>'
            + "".join(f'<ellipse cx="{x}" cy="-4" rx="{r}" ry="{r + 2}" fill="{EYE}"/>' for x in (-e, e)) + f'<g class="pu">{rr(-e - w / 2, -4 - h / 2, w, h, INK)}{rr(e - w / 2, -4 - h / 2, w, h, INK)}</g>'
            + f'<path d="{NOSE}" fill="#c23a55"' + (' transform="translate(0 -9) scale(1.4)"' if small else "") + f"/>{mouth}")


def paw(x, f=FUR): return f'<rect x="{x - 24}" y="150" width="48" height="58" rx="24" fill="{f}"/><path d="M{x - 8} 205v-13M{x + 8} 205v-13" fill="none" stroke="{STRIPE}" stroke-width="4.5" stroke-linecap="round"/>'


def grad(i, a, b): return f'<linearGradient id="{i}" x1="0" y1="0" x2="0" y2="1"><stop stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient>'


# Морда во всю плитку: поле 256 = плитка, зелёный виден только между ушами и по углам
FACE = "M-10 270V128C-6 92 6 52 22 22C28 10 40 8 49 17L89 58C114 51 142 51 167 58L207 17C216 8 228 10 234 22C250 52 262 92 266 128V270Z"
FEARS = "M35 43C27 60 20 80 17 98C32 80 49 69 68 64L45 41C41 37 37 38 35 43ZM221 43C229 60 236 80 239 98C224 80 207 69 188 64L211 41C215 37 219 38 221 43Z"


def face(i, small=False, paws=False):
    dy = -8 if paws else 0; r, w, h, e = (37, 23, 60, 53) if small else (35, 20, 58, 53); y = 136 + dy
    marks = rr(117, 58, 22, 50 + dy / 2, STRIPE) + rr(81, 66, 19, 33 + dy / 2, STRIPE) + rr(156, 66, 19, 33 + dy / 2, STRIPE)
    cheeks = "" if small else "".join(rr(x, v + dy, 44, 15, STRIPE) for x, v in ((-18, 156), (-18, 184), (230, 156), (230, 184)))
    mouth = "" if small else f'<path d="M128 {207 + dy}C128 222 108 225 101 215M128 {207 + dy}C128 222 148 225 155 215" fill="none" stroke="#8a3f1e" stroke-width="7" stroke-linecap="round"/>'
    k = 1.95 if small else 1.65
    legs = "".join(f'<rect x="{x - 41}" y="207" width="82" height="90" rx="41" fill="#e2690c"/><rect x="{x - 38}" y="212" width="76" height="90" rx="38" fill="{FUR}"/><path d="M{x - 13} 262v-24M{x + 13} 262v-24" stroke="{STRIPE}" stroke-width="7" stroke-linecap="round"/>' for x in (52, 204)) if paws else ""
    return (f'<clipPath id="{i}"><path d="{FACE}"/></clipPath><path d="{FACE}" fill="{FUR}"/><g clip-path="url(#{i})"><path d="M205 0C236 70 240 170 190 262H280V0Z" fill="{SHADE}"/>{cheeks}</g><path d="{FEARS}" fill="#ffd0b0"/>{marks}'
            f'<ellipse cx="105" cy="{208 + dy}" rx="35" ry="28" fill="{CREAM}"/><ellipse cx="151" cy="{208 + dy}" rx="35" ry="28" fill="{CREAM}"/>'
            + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r + 3}" fill="{EYE}"/>' for x in (128 - e, 128 + e)) + rr(128 - e - w / 2, y - h / 2, w, h, INK) + rr(128 + e - w / 2, y - h / 2, w, h, INK)
            + f'<path transform="translate(128 {(188 if small else 184) + dy}) scale({k}) translate(0 -23)" d="{NOSE}" fill="#c23a55"/>{mouth}{legs}')


def icon(paws=False):
    T = squircle(512, 512, 412)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024"><title>Bosogram</title><defs>{grad("t", G1, G2)}
<linearGradient id="r" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#fff" stop-opacity=".4"/><stop offset=".3" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".18"/></linearGradient>
<clipPath id="c"><path d="{T}"/></clipPath><filter id="s" x="-20%" y="-20%" width="140%" height="150%"><feDropShadow dx="0" dy="12" stdDeviation="12" flood-color="#000" flood-opacity=".32"/></filter></defs>
<path d="{T}" fill="url(#t)" filter="url(#s)"/><g clip-path="url(#c)"><g transform="translate(100 100) scale(3.21875)">{face("h", paws=paws)}</g></g><path d="{T}" fill="none" stroke="url(#r)" stroke-width="5"/></svg>'''


def small(i="k", r=470):      # 16 и 32 px: глаза крупнее, без рта и полос на щеках
    T = squircle(512, 512, r); z = r / 128
    return f'<clipPath id="{i}c"><path d="{T}"/></clipPath><path d="{T}" fill="url(#{i}t)"/><g clip-path="url(#{i}c)"><g transform="translate({512 - r} {512 - r}) scale({z:.4f})">{face(i, True)}</g></g>'


def peek():      # кот для сайта: выглядывает из-за окна, лапы лежат на краю. Край на высоте 174
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="36 4 184 208"><title>Bosogram</title><clipPath id="pe"><rect width="256" height="174"/></clipPath><g clip-path="url(#pe)"><g transform="translate(128 118) scale(1.12)">{head("pk")}</g></g>{paw(64)}{paw(192)}</svg>'


f = instantiateVariableFont(TTFont(H / "fonts/Geologica.ttf"), {"wght": 740, "CRSV": 0, "SHRP": 0, "slnt": 0})
gs, cm = f.getGlyphSet(), f.getBestCmap(); s = 200 / f["OS/2"].sCapHeight


def word(x, base):
    out = []
    for ch in "Bosogram":
        g = cm[ord(ch)]; p = SVGPathPen(gs, lambda v: f"{v:.1f}".rstrip("0").rstrip("."))
        gs[g].draw(TransformPen(p, (s, 0, 0, -s, x, base))); out.append(f'<path d="{p.getCommands()}"/>'); x += gs[g].width * s - 4
    return "".join(out), x


(I / "cat.svg").write_text(icon())
(I / "small.svg").write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024"><title>Bosogram</title><defs>{grad("kt", G1, G2)}</defs>{small()}</svg>')
(H / "peek.svg").write_text(peek())
w, x = word(322, 228)
for n, c in (("wordmark", INK), ("wordmark-white", "#fff")):
    (H / f"{n}.svg").write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 -14 {x:.0f} 308" fill="{c}"><title>Bosogram</title><defs>{grad("wt", "#1d7371", "#12504f")}</defs><g transform="translate(-12 -14) scale(.283)">{small("w")}</g>{w}</svg>')
# одним цветом: морда с прорезанными глазами
eye = lambda x: f"M{x - 22} -4A22 24 0 1 0 {x + 22} -4A22 24 0 1 0 {x - 22} -4ZM{x - 6.5} -15.5A6.5 6.5 0 0 1 {x + 6.5} -15.5V7.5A6.5 6.5 0 0 1 {x - 6.5} 7.5Z"
mono = f'<path fill-rule="evenodd" d="{HEAD}{eye(-33)}{eye(33)}{NOSE}"/>'
(H / "mark.svg").write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256" fill="{INK}"><title>Bosogram</title><g transform="translate(128 148) scale(1.4)">{mono}</g></svg>')
(H / "wordmark-ink.svg").write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 -14 {x:.0f} 308" fill="{INK}"><title>Bosogram</title><g transform="translate(136 152) scale(1.4)">{mono}</g>{w}</svg>')
# строка меню, 18x18 pt: сплошная морда, глаза = две прорези-полосы по целым точкам
tiny = re.sub(r"(-?\d+) (-?\d+)", lambda m: f"{int(m[1]) * .105 + 9:.2f} {int(m[2]) * .105 + 10.6:.2f}", HEAD)
slit = lambda x: f"M{x} 9A1 1 0 0 1 {x + 2} 9V12A1 1 0 0 1 {x} 12Z"
(H / "menubar.svg").write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 18 18"><title>Bosogram</title><path fill="#000" fill-rule="evenodd" d="{tiny}{slit(5)}{slit(11)}"/></svg>')
