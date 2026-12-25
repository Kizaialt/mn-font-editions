# FONTLOG for Bukh MN

Bukh MN is a modified version of **Yokawerad** v0.790 (https://www.glukfonts.pl/font.php?font=Yokawerad), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

RESERVED FONT NAME 'Yokawerad': released as 'Bukh MN', with every name record except the copyright notice renamed (OFL requires the copyright line be kept).

## Changelog

### 2026-12-25 - signs - Font Shuugch project

Added №, drawn from the font's own shapes by tools/signs.py (corrections in tools/signs.json).
No existing glyph, width or kerning was changed.

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `BukhMN-Regular.ttf` (from `Yokawerad.ttf`)

- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `afii10037`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: 'v' merged with a straight stem (union) from afii10082: width 279, x=423, down to y=-231; kerning from `afii10085`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 54.5 (= 0.78 x crossbar 70), angle 20 deg, x 196..804 (62% of the crossbar), centre lines cross the stem axis at y=218.4 and y=403.9; white gaps baseline/between/crossbar = (79.6, 127.4, 111.5) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/yokawerad.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `BukhMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Yokawerad Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
