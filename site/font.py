"""Шрифт сайта: Geologica, одна ось толщины. Основной файл: латиница и кириллица; geologica-vi: вьетнамские буквы, грузятся только там, где нужны. brand/.venv/bin/python site/font.py"""
import io, pathlib
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools import subset
R = pathlib.Path(__file__).parent.parent
b = io.BytesIO(); instantiateVariableFont(TTFont(R / "brand/fonts/Geologica.ttf"), {"CRSV": 0, "SHRP": 0, "slnt": 0, "wght": (350, 750)}).save(b)


def cut(name, codes):
    b.seek(0); f = TTFont(b); s = subset.Subsetter(subset.Options()); s.populate(unicodes=codes); s.subset(f); f.flavor = "woff2"; f.save(R / "site/static" / name)


cut("geologica.woff2", [*range(0x20, 0x7f), *range(0xa0, 0xad), *range(0xae, 0x180), *range(0x400, 0x460), 0x490, 0x491, 0x2013, 0x2014, 0x2018, 0x2019, 0x201c, 0x201d, 0x201e, 0x2026, 0x2116])
cut("geologica-vi.woff2", [0x1a0, 0x1a1, 0x1af, 0x1b0, *range(0x300, 0x324), *range(0x1ea0, 0x1efa)])
