# FONTLOG for Risha Neo MN

Risha Neo MN is a modified version of **Risha Neo** v1.000 (https://github.com/isamirivers/Risha-Neo), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name; the edition is still named 'Risha Neo MN' so it never clashes with the original.

## Changelog

### 2026-12-25 - signs - Font Shuugch project

Added № « » – “ ”, drawn from the font's own shapes by tools/signs.py (corrections in tools/signs.json).
No existing glyph, width or kerning was changed.

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `RishaNeoMN-Regular.ttf` (from `RishaNeo.ttf`)

Contour direction: the original's outlines of `I`, `T`, `V`, `uni041D`, `uni043D`, `v` run counter-clockwise (PostScript order); the new glyphs are built in TrueType order (clockwise outer contours), the original glyphs are left as they are.

- U+04E8 Ө `uni04E8`: 'uni041E' + bar from uni041D crossbar: thickness 252.0, centre y=768.0, x 191..1465 (default); kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: 'uni043E' + bar from uni043D crossbar: thickness 252.0, centre y=768.0, x 210..851 (default); kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: 'V' arms raised to meet at 0.45 of its height + straight stem to the baseline (union): stem width 252, x=694; kerning: Latin `V`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `V`.
- U+04AF ү `uni04AF`: 'v' arms raised to meet at 0.45 of its height + straight stem to the baseline (union): stem width 252, x=500; kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 196.6 (= 0.78 x crossbar 252), angle 20 deg, x 323..1105 (62% of the crossbar), centre lines cross the stem axis at y=392.1 and y=833.8; white gaps baseline/between/crossbar = (145.3, 232.5, 203.5) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/rishaneo.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `RishaNeoMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Risha Neo Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
