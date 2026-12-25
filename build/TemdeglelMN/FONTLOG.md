# FONTLOG for Temdeglel MN

Temdeglel MN is a modified version of **Tedeev** v1.100 (https://github.com/silentbay/Tedeev), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

RESERVED FONT NAME 'Tedeev': released as 'Temdeglel MN', with every name record except the copyright notice renamed (OFL requires the copyright line be kept).

## Changelog

### 2026-12-25 - signs - Font Shuugch project

Embedding flag (OS/2 fsType) 8 -> 0: the licence allows embedding (tools/signs.py).
No existing glyph, width or kerning was changed.

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `TemdeglelMN-Regular.ttf` (from `Tedeev.ttf`)

Contour direction: the original's outlines of `uni041D`, `uni041E`, `uni0423`, `uni043D`, `uni043E`, `uni0440` run counter-clockwise (PostScript order); the new glyphs are built in TrueType order (clockwise outer contours), the original glyphs are left as they are.

- U+04E8 Ө `uni04E8`: 'uni041E' merged with a bar (union): thickness 147, centre y=1081, x 467..2037; kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: 'uni043E' merged with a bar (union): thickness 139, centre y=505, x 111..1119; kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: put together from 2 parts; kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: 'v' merged with a straight stem (union) from uni0440: width 150, x=147, down to y=-900; kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: put together from 4 parts; kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/tedeev.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `TemdeglelMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Tedeev Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
