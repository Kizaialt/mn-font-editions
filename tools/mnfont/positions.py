"""Keeps letters where the original draws them.

A TrueType letter is drawn at (side bearing) - (xMin in its header). Saving a font recalculates xMin from the outline;
where the original's header was old or the outline has a stray point, the bearing must change by the same amount,
or the letter jumps sideways. `keep` does that right after a font is opened.
"""


def keep(font):
    """Returns the letters whose header was wrong: {glyph: units}"""
    if "glyf" not in font:
        return {}
    glyf, hm, fixed, done = font["glyf"], font["hmtx"].metrics, {}, set()

    def go(g):
        if g in done:
            return
        done.add(g)
        gl = glyf[g]
        if not getattr(gl, "numberOfContours", 0):
            return
        old = gl.xMin
        if gl.isComposite():            # its bounds are taken from the headers of its parts: those first
            for c in gl.components:
                go(c.glyphName)
        gl.recalcBounds(glyf)
        if gl.xMin != old:
            adv, lsb = hm[g]
            hm[g] = (adv, lsb + gl.xMin - old)
            fixed[g] = gl.xMin - old

    for g in font.getGlyphOrder():
        go(g)
    return fixed
