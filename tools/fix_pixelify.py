"""Pixelify Sans draws У exactly like Y, so in a Mongolian text У could not be told from Ү.
У gets the shape of the font's own у, raised by two pixels to the height of the capitals (both are seven pixels tall).
Changes the source before the build and can be run again:

    python -P tools/fix_pixelify.py && python -P tools/build_mn.py tools/families/pixelifysans.json && python -P tools/signs.py pixelifysans
"""
import copy
from fontTools.ttLib import TTFont

P = "sources/pixelifysans/PixelifySans-Regular.ttf"
f = TTFont(P); c = f.getBestCmap(); g = f["glyf"]
big, small, latin = c[ord("У")], c[ord("у")], c[ord("Y")]
up = g[latin].yMax - g[small].yMax
if g[big].getCoordinates(g)[0] == g[latin].getCoordinates(g)[0]:
    n = copy.deepcopy(g[small]); n.coordinates.translate((0, up)); n.recalcBounds(g); g[big] = n
    f["hmtx"][big] = (f["hmtx"][small][0], n.xMin); f.save(P); print(f"У: the shape of у, raised by {up}")
else:
    print("У is changed already")
