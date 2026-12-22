"""Finds fonts where a letter of the Mongolian alphabet is the "missing letter" box, or empty.

    python tools/check_letters.py font.ttf [...]      default: every font in build/. Exits 1 if any are found.

Reads full fonts: web previews leave the box's outline out, so nothing can be compared there.
"""
import pathlib, sys
from concurrent.futures import ProcessPoolExecutor
from fontTools.pens.recordingPen import DecomposingRecordingPen
from fontTools.ttLib import TTFont

LETTERS = "АБВГДЕЁЖЗИЙКЛМНОӨПРСТУҮФХЦЧШЩЪЫЬЭЮЯ"


def outline(gs, name):
    p = DecomposingRecordingPen(gs)
    gs[name].draw(p)
    return p.value


def check(path):
    f = TTFont(path, lazy=True)
    cm, gs = f.getBestCmap(), f.getGlyphSet()
    box = outline(gs, ".notdef")
    out = []
    for c in LETTERS + LETTERS.lower() + "₮":
        o = outline(gs, cm[ord(c)]) if ord(c) in cm else None
        if o is None:
            out.append(c + " missing")
        elif not o:
            out.append(c + " empty")
        elif o == box:
            out.append(c + " is the box")
    return out


if __name__ == "__main__":
    root = pathlib.Path(__file__).resolve().parent.parent
    files = sys.argv[1:] or sorted(map(str, root.glob("build/*/*.ttf")))
    with ProcessPoolExecutor(6) as ex:
        res = list(zip(files, ex.map(check, files, chunksize=4)))
    for p, r in res:
        if r:
            print(pathlib.Path(p).name, "|", "; ".join(r))
    print(len(files), "fonts,", sum(bool(r) for _, r in res), "with a problem")
    sys.exit(any(r for _, r in res))
