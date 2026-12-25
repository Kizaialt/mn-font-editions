# FONTLOG for Talst MN

Talst MN is a modified version of **Hooskai Chamfered Square** v1.100 (https://github.com/SiberiaHusky/Hooskai-Chamfered-Square), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

RESERVED FONT NAME 'Hooskai Chamfered Square': released as 'Talst MN', with every name record except the copyright notice renamed (OFL requires the copyright line be kept).

## Changelog

### 2026-12-25 - signs - Font Shuugch project

Added № « » – — “ ”, drawn from the font's own shapes by tools/signs.py (corrections in tools/signs.json).
No existing glyph, width or kerning was changed.

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `TalstMN-Regular.ttf` (from `HooskaiChamferedSquare-Regular.ttf`)

Contour direction: the original's outlines of `u041E`, `u043E` run counter-clockwise (PostScript order); the new glyphs are built in TrueType order (clockwise outer contours), the original glyphs are left as they are.

- U+04E8 Ө `uni04E8`: 'u041E' + bar from u041D crossbar: thickness 286.0, centre y=717.0, x 358..1506 (default); kerning from `u041E`; mark anchors from `u041E`.
- U+04E9 ө `uni04E9`: 'u043E' + bar from u043D crossbar: thickness 286.0, centre y=717.0, x 358..1506 (default); kerning from `u043E`; mark anchors from `u043E`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `u0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: composite of 'Y' (offset 0,0); kerning from `u0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 223.9 (= 0.78 x crossbar 287), angle 20 deg, x 487..1377 (62% of the crossbar), centre lines cross the stem axis at y=367.6 and y=744.7; white gaps baseline/between/crossbar = (86.7, 138.8, 121.4) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/hooskai.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `TalstMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Hooskai Chamfered Square Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
