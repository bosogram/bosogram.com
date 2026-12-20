#!/usr/bin/env python3
"""Проверить переводы site/lang/*.json против английского из text.py.  python3 site/check_lang.py [код ...]"""
import json, pathlib, re, sys
from text import EN, SKIP

H = pathlib.Path(__file__).parent
KEEP = {"Bosogram", "Telegram", "3 pt", "8 pt", "10 pt", "GitHub"}


def walk(v, path=""):
    if isinstance(v, str): yield path, v
    elif isinstance(v, dict):
        for k, x in v.items(): yield from walk(x, f"{path}.{k}")
    elif isinstance(v, (list, tuple)):
        for i, x in enumerate(v): yield from walk(x, f"{path}[{i}]")


def check(code, t):
    bad = []; en = {k: v for k, v in EN.items() if k not in SKIP}
    if set(t) != set(en): return [f"ключи: лишние {sorted(set(t) - set(en))}, нет {sorted(set(en) - set(t))}"]
    for k in en:
        if isinstance(en[k], list) and len(t[k]) != len(en[k]): bad.append(f"{k}: {len(t[k])} строк вместо {len(en[k])}")
    if bad: return bad
    for (p, a), (q, b) in zip(walk(en), walk(t)):
        if p != q: bad.append(f"порядок: {p} / {q}"); break
        if a and not b.strip(): bad.append(f"пусто: {p}")
        for h in ("{gh}", "{gpl}", "{boso}"):
            if a.count(h) != b.count(h): bad.append(f"{p}: {h} {b.count(h)} вместо {a.count(h)}")
        if "Bosogram" in a and "Bosogram" not in b and not p.startswith(".qa"): bad.append(f"{p}: пропало Bosogram")
        if a == b and re.search("[A-Za-z]{4}", a) and a not in KEEP and not p.startswith(".days") and not p.startswith(".chats") and not p.startswith(".msgs"): bad.append(f"{p}: не переведено: {a}")
        if b != b.strip() or "  " in b: bad.append(f"{p}: лишний пробел")
    names = {}
    for i, (a, b) in enumerate(zip(en["msgs"], t["msgs"])):
        if len(a) != len(b): bad.append(f"msgs[{i}]: длина"); continue
        if a[0] in ("#", "*", "me") or b[0] in ("#", "*", "me"):
            if a[0] != b[0]: bad.append(f"msgs[{i}]: кто пишет, {b[0]} вместо {a[0]}")
        if a[0] == "#" and a[1] != b[1]: bad.append(f"msgs[{i}]: номер дня")
        who = (a[1], b[1]) if a[0] == "*" else (a[0], b[0])
        if who[0] not in ("#", "me") and names.setdefault(who[0], who[1]) != who[1]: bad.append(f"msgs[{i}]: имя {who[1]} вместо {names[who[0]]}")
        if a[0] == "*" and "4417" not in b[2]: bad.append("в сообщении нет кода 4417")
    if "4417" not in t["found"]: bad.append("found: нет 4417")
    for n in names.values():
        if n not in t["chat_sub"]: bad.append(f"chat_sub: нет имени {n}")
    for i, (a, b) in enumerate(zip(en["chats"], t["chats"])):
        if a[3] != b[3]: bad.append(f"chats[{i}]: счётчик {b[3]}")
    if t["chats"][0][0] != t["chat_title"]: bad.append("chats[0] и chat_title разные")
    if len(t["title"]) > 75: bad.append(f"title {len(t['title'])} знаков, нужно до 75")
    if len(t["desc"]) > 185: bad.append(f"desc {len(t['desc'])} знаков, нужно до 185")
    return bad


if __name__ == "__main__":
    fs = [H / "lang" / f"{c}.json" for c in sys.argv[1:]] or sorted((H / "lang").glob("*.json")); n = 0
    for f in fs:
        try: bad = check(f.stem, json.loads(f.read_text()))
        except Exception as x: bad = [f"{type(x).__name__}: {x}"]
        print(f.stem, "OK" if not bad else "\n  " + "\n  ".join(bad)); n += bool(bad)
    sys.exit(bool(n))
