"""Шрифт сайта: Geologica, латиница и кириллица, одна ось толщины. brand/.venv/bin/python site/font.py"""
import io, pathlib
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools import subset
R = pathlib.Path(__file__).parent.parent
b = io.BytesIO(); instantiateVariableFont(TTFont(R / "brand/fonts/Geologica.ttf"), {"CRSV": 0, "SHRP": 0, "slnt": 0, "wght": (350, 750)}).save(b); b.seek(0); f = TTFont(b)
o = subset.Options(); s = subset.Subsetter(o)
s.populate(unicodes=[*range(0x20, 0x7f), *range(0xa0, 0xad), *range(0xae, 0x180), *range(0x400, 0x460), 0x490, 0x491, 0x2013, 0x2014, 0x2018, 0x2019, 0x201c, 0x201d, 0x201e, 0x2026, 0x2116])
s.subset(f); f.flavor = "woff2"; f.save(R / "site/static/geologica.woff2")
