# FONTLOG for Chuluu MN

Chuluu MN is a modified version of **Mikodacs** v0.280 (https://www.glukfonts.pl/font.php?font=Mikodacs), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

RESERVED FONT NAME 'Mikodacs': released as 'Chuluu MN', with every name record except the copyright notice renamed (OFL requires the copyright line be kept).

## Changelog

### 2026-12-25 - signs - Font Shuugch project

Added №, drawn from the font's own shapes by tools/signs.py (corrections in tools/signs.json).
No existing glyph, width or kerning was changed.

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `ChuluuMN-Regular.ttf` (from `Mikodacs.ttf`)

- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `afii10037`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: 'v' merged with a straight stem (union) from afii10082: width 800, x=981, down to y=-800; kerning from `afii10085`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 436.8 (= 0.78 x crossbar 560), angle 20 deg, x 405..1595 (62% of the crossbar), centre lines cross the stem axis at y=688.3 and y=1536.0; white gaps baseline/between/crossbar = (239.3, 382.8, 335.0) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/mikodacs.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `ChuluuMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Mikodacs Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
