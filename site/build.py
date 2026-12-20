#!/usr/bin/env python3
"""Собрать сайт bosogram.com в site/dist: английский в корне, остальные языки в /код/.  python3 site/build.py"""
import hashlib, pathlib, re, shutil
from html import escape as e
from text import LANGS, load

H = pathlib.Path(__file__).parent; B = H.parent / "brand"; D = H / "dist"; URL = "https://bosogram.com"; ALL = load()
GH = "https://github.com/bosogram"; GPL = GH + "/bosogram.com/blob/main/LICENSE"
VER = hashlib.sha256((H / "static/site.css").read_bytes() + (H / "static/site.js").read_bytes()).hexdigest()[:8]


def inline(name, cls, label=""):
    s = (B / name).read_text()
    s = re.sub(r"<title>.*?</title>", "", s)
    return s.replace("<svg ", f'<svg class="{cls}" ' + (f'role="img" aria-label="{label}" ' if label else 'aria-hidden="true" '), 1)


def links(s): return e(s).replace("{gh}", f'<a href="{GH}">GitHub</a>').replace("{gpl}", f'<a href="{GPL}">GNU GPL v2</a>').replace("{boso}", '<a href="https://boso.com">BOSO&nbsp;GROUP&nbsp;LLC</a>')      # {gh}, {gpl} и {boso} в text.py


def head(h1):      # доля от полного размера заголовка: длинное слово должно влезать в строку
    if re.search("[\u3040-\u30ff\u4e00-\u9fff\uac00-\ud7af]", h1): return .72
    return round(min(1, 9.5 / max(map(len, h1.split())), 21 / len(h1) if len(h1) > 20 else 1), 2)


def hreflang(t): return "zh-Hans" if t["code"] == "zh" else t["code"]


def flag(t): return f'<i class="fl" style="--i:{list(LANGS).index(t["code"])}"></i>'


def tongues(t):
    return "".join(f'<li><a href="{x["path"]}" lang="{x["lang"]}" hreflang="{hreflang(x)}"{" aria-current=page" if x is t else ""}>{flag(x)}{x["name"]}</a></li>' for x in ALL.values())


def chats(t):
    out = []
    for i, (n, m, h, c) in enumerate(t["chats"]):
        out.append(f'<div class="row{" cur" if i == 0 else ""}"><i class="av a{i % 6}">{e(n[0])}</i><b>{e(n)}</b><time>{h}</time><span>{e(m)}</span>' + (f"<em>{c}</em>" if c else "") + "</div>")
    return "".join(out)


def msgs(t):
    out, at, last = [], 0, None
    for m in t["msgs"]:
        if m[0] == "#": out.append(f'<p class="day">{e(t["days"][m[1]])}</p>'); last = None; at = 560 if m[1] < 4 else 846; continue
        code = m[0] == "*"; who, text = (m[1], m[2]) if code else m; at += 2 + len(out) * 5 % 4 * (5 if at < 840 else 0)
        cls = "m me" if who == "me" else "m"
        name = f"<b>{e(who)}</b>" if who != "me" and who != last else ""
        out.append(f'<p class="{cls}{" first" if who != last else ""}"{" id=code" if code else ""}>{name}{e(text)}<time>{at // 60}:{at % 60:02d}</time></p>'); last = who
    return "".join(out)


def page(t): return tidy(markup(t), t["code"])


def tidy(h, lang):      # неразрывные пробелы: тире не уходит в начало строки, «для Mac» не рвётся
    n = chr(160)
    for a in (" — ", " Mac", " API", " v2"): h = h.replace(a, n + a[1:])
    return re.sub(r"(?<=[ >(])([вксоуиаяВКСОУИАЯ]|не|за|на|по|от|до|из) (?=[а-яё])", lambda m: m[1] + n, h) if lang == "ru" else h


def markup(t):
    g = {k: links(v) for k, v in t.items() if isinstance(v, str)}
    bars = "".join(f'<figure class="bar b{i}"><div><i></i></div><figcaption><b dir="ltr">{a}</b>{e(b)}</figcaption></figure>' for i, (a, b) in enumerate(t["bars"]))
    places = "".join(f"<li><b>{e(a)}</b><span>{e(b)}</span></li>" for a, b in t["places"])
    qa = "".join(f"<div><dt>{e(a)}</dt><dd>{links(b)}</dd></div>" for a, b in t["qa"])
    story = "".join(f"<p>{e(x)}</p>" for x in t["story"])
    bar = '<div class="track" aria-hidden="true"><div class="knob"></div></div>'
    return f"""<!DOCTYPE html>
<html lang="{g['lang']}" dir="{g['dir']}" style="--k:{head(t['h1'])}">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{g['title']}</title><meta name="description" content="{g['desc']}">
<link rel="canonical" href="{URL}{g['path']}">{"".join(f'<link rel="alternate" hreflang="{hreflang(x)}" href="{URL}{x["path"]}">' for x in ALL.values())}<link rel="alternate" hreflang="x-default" href="{URL}/">
<link rel="icon" href="/icon.svg" type="image/svg+xml"><link rel="icon" href="/icon-32.png" sizes="32x32"><link rel="apple-touch-icon" href="/icon-180.png">
<meta property="og:type" content="website"><meta property="og:title" content="{g['title']}"><meta property="og:description" content="{g['desc']}"><meta property="og:url" content="{URL}{g['path']}"><meta property="og:image" content="{URL}/share-{g['code']}.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0F4A4B"><link rel="preload" href="/geologica.woff2" as="font" type="font/woff2" crossorigin><link rel="stylesheet" href="/site.css?{VER}"><script src="/site.js?{VER}" defer></script>
</head>
<body>
<a class="skip" href="#main">{g['skip']}</a>
<div class="hero">
<header><a class="logo" href="{g['path']}">{inline('wordmark-white.svg', 'wm', 'Bosogram')}</a><nav><a href="{GH}">GitHub</a><details class="langs"><summary aria-label="{g['lang_label']}: {g['name']}">{flag(t)}<span>{g['name']}</span></summary><ul>{tongues(t)}</ul></details></nav></header>
<main id="main">
<div class="say"><h1>{g['h1']}</h1><p class="sub">{g['sub']}</p><p class="status">{g['status']}</p><p class="free">{g['free']}</p></div>
<div class="try">
<p class="task" aria-live="polite" data-found="{g['found']}">{g['task']}</p>
<div class="stage">{inline('peek.svg', 'cat')}<div class="win" data-mode="on">
<div class="side"><div class="top"><span class="dots"><i></i><i></i><i></i></span><span class="find">{g['search']}</span></div><div class="pane"><div class="scroll" tabindex="0" role="region" aria-label="{g['list_label']}">{chats(t)}</div>{bar}</div></div>
<div class="conv"><div class="top"><div><b>{g['chat_title']}</b><span>{g['chat_sub']}</span></div></div><div class="pane"><div class="scroll talk" tabindex="0" role="region" aria-label="{g['conv_label']}">{msgs(t)}</div>{bar}</div><div class="field">{g['msg']}</div></div>
</div></div>
<div class="ctl"><div class="seg" role="group" aria-label="{g['mode']}"><span>{g['mode']}</span><button type="button" data-set="off" aria-pressed="false">{g['off']}</button><button type="button" data-set="on" aria-pressed="true">{g['on']}</button></div><small>{g['demo_note']}</small></div>
</div>
</main>
</div>
<section class="width"><div class="txt"><h2>{g['w_h']}</h2><p>{g['w_p']}</p><small>{g['scale']}</small></div><div class="bars">{bars}</div></section>
<section class="where"><div class="txt"><h2>{g['p_h']}</h2><p>{g['p_p']}</p></div><ul>{places}</ul><div class="rules"><p>{g['rule1']}</p><p>{g['rule2']}</p></div></section>
<section class="story"><h2>{g['s_h']}</h2><div>{story}<p class="asis">{g['asis']}</p></div></section>
<section class="qa"><h2>{g['q_h']}</h2><dl>{qa}</dl></section>
<footer><p class="end">{g['end']}</p><p class="cats">{g['cats']}</p>{inline('wordmark-white.svg', 'wm')}<div class="foot"><p>{g['legal']}</p><p>{g['privacy']}</p><p><a href="{GH}">GitHub</a><a href="{GPL}">{g['lic']}</a><a href="https://boso.com">{g['made']}</a></p></div><nav class="tongues" aria-label="{g['lang_label']}"><ul>{tongues(t)}</ul></nav></footer>
</body>
</html>
"""


def share(t):      # картинка для ссылок: снимается из этой страницы скриптом pictures.sh
    return f"""<!DOCTYPE html><html lang="{t['lang']}" dir="{t['dir']}" style="--k:{head(t['h1'])}"><meta charset="utf-8"><link rel="stylesheet" href="../static/site.css"><style>@font-face{{font-family:Geologica;src:url(../static/geologica.woff2);font-weight:350 750}}@font-face{{font-family:Geologica;src:url(../static/geologica-vi.woff2);font-weight:350 750;unicode-range:U+1A0-1B0,U+300-323,U+1EA0-1EF9}}</style><body class="share">{inline('wordmark-white.svg', 'wm')}<h1>{e(t['h1'])}</h1><p>{e(t['status'])}</p><img src="../../brand/icon/png/512.png" alt=""></body>"""


if __name__ == "__main__":
    shutil.rmtree(D, ignore_errors=True); D.mkdir(); (H / "share").mkdir(exist_ok=True)
    for f in (H / "static").iterdir(): shutil.copy(f, D)
    for a, b in (("small.svg", "icon.svg"), ("png/32.png", "icon-32.png"), ("png/128.png", "icon-128.png")): shutil.copy(B / "icon" / a, D / b)
    shutil.copy(B / "fonts/OFL-Geologica.txt", D)
    for t in ALL.values():
        o = D / t["path"].strip("/"); o.mkdir(exist_ok=True); (o / "index.html").write_text(page(t)); (H / f"share/{t['code']}.html").write_text(share(t))
    (D / "404.html").write_text('<!DOCTYPE html><meta charset="utf-8"><title>404 · Bosogram</title><link rel="stylesheet" href="/site.css"><body class="nf"><h1>404</h1><p><a href="/">bosogram.com</a></p></body>')
    (D / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {URL}/sitemap.xml\n")
    (D / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(f"<url><loc>{URL}{t['path']}</loc></url>" for t in ALL.values()) + "</urlset>\n")
    print(len(ALL), "языков, dist:", sum(f.stat().st_size for f in D.rglob("*") if f.is_file()) // 1024, "КБ")
