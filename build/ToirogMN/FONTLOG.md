# FONTLOG for Toirog MN

Toirog MN is a modified version of **Omnibus** v1.000 (https://fontlibrary.org/en/font/omnibus-sans-serif), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

RESERVED FONT NAME 'Omnibus Sans Serif': released as 'Toirog MN', with every name record except the copyright notice renamed (OFL requires the copyright line be kept).

## Changelog

### 2026-12-25 - signs - Font Shuugch project

Embedding flag (OS/2 fsType) 8 -> 0: the licence allows embedding (tools/signs.py).
No existing glyph, width or kerning was changed.

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `ToirogMN-Regular.ttf` (from `Omnibus Sans Serif.ttf`)

- U+04E8 Ө `uni04E8`: 'uni041E' + bar from uni041D crossbar: thickness 77.0, centre y=385.5, x 39..732 (default); kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: 'uni043E' + bar from uni043D crossbar: thickness 77.0, centre y=289.5, x 40..539 (default); kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: 'v' merged with a straight stem (union) from uni0440: width 77, x=290, down to y=-193; kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 60.1 (= 0.78 x crossbar 77), angle 20 deg, x 146..625 (62% of the crossbar), centre lines cross the stem axis at y=217.0 and y=437.8; white gaps baseline/between/crossbar = (98.0, 156.9, 137.3) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/omnibus.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `ToirogMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Omnibus Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
