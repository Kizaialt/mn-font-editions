"""static instances of variable originals (Google Fonts): Pixelify Sans, STIX Two Text; and Elastre's own static files"""
import os, subprocess, json, sys
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from fontTools.ttLib.removeOverlaps import removeOverlaps
H = "D:/Claude/font-packs/sweep38/src/"
def gh(repo, f, p):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    if not os.path.exists(p):
        import urllib.parse
        with open(p, "wb") as fh: subprocess.run(["gh", "api", "-H", "Accept: application/vnd.github.raw", f"repos/{repo}/contents/{urllib.parse.quote(f)}"], stdout=fh, check=True)
    return p
def inst(var, fid, code, **loc):
    f = instancer.instantiateVariableFont(TTFont(var), loc, inplace=False, overlap=instancer.OverlapMode.REMOVE)
    p = f"{H}{fid}/{code}/{fid}-{code}.ttf"; os.makedirs(os.path.dirname(p), exist_ok=True); f.save(p); print(p, os.path.getsize(p) // 1024, "K")
a = gh("google/fonts", "ofl/pixelifysans/PixelifySans[wght].ttf", H + "pixelifysans/var/PixelifySans[wght].ttf")
print([(x.axisTag, x.minValue, x.maxValue) for x in TTFont(a)["fvar"].axes])
for w in (500, 600, 700): inst(a, "pixelifysans", str(w), wght=w)
a = gh("google/fonts", "ofl/stixtwotext/STIXTwoText[wght].ttf", H + "stixtwotext/var/STIXTwoText[wght].ttf")
b = gh("google/fonts", "ofl/stixtwotext/STIXTwoText-Italic[wght].ttf", H + "stixtwotext/var/STIXTwoText-Italic[wght].ttf")
for w in (400, 500, 600, 700):
    if w > 400: inst(a, "stixtwotext", str(w), wght=w)
    inst(b, "stixtwotext", f"{w}i", wght=w)
for c, n in {"401": "Mega", "402": "Ultra", "403": "SuperExpressive", "404": "MegaExpressive", "405": "UltraExpressive"}.items():
    gh("hofaschen/elastre", f"fonts/ttf/Elastre-{n}.ttf", f"{H}elastre/{c}/Elastre-{n}.ttf")
