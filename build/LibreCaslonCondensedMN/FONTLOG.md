# FONTLOG for Libre Caslon Condensed MN

Libre Caslon Condensed MN is a modified version of **Libre Caslon Cyrillic Condensed** v3.000 (https://github.com/alexburba/Libre-Caslon-Cyrillic), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name; the edition is still named 'Libre Caslon Condensed MN' so it never clashes with the original.

## Changelog

### 2026-12-25 - signs - Font Shuugch project

Added №, drawn from the font's own shapes by tools/signs.py (corrections in tools/signs.json).
No existing glyph, width or kerning was changed.

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `LibreCaslonCondensedMN-Regular.ttf` (from `LibreCaslonCyrCondensed-Regular.ttf`)

- U+04E8 Ө `uni04E8`: 'uni041E' + bar from uni041D crossbar: thickness 84.0, centre y=761.5, x 192..1139 (default); kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: 'uni043E' + bar from uni043D crossbar: thickness 62.0, centre y=524.0, x 160..821 (default); kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: 'v' merged with a straight stem (union) from uni0440: width 164, x=432, down to y=-495; kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 64.0 (= 0.78 x crossbar 82), angle 20 deg, x 239..965 (62% of the crossbar), centre lines cross the stem axis at y=426.3 and y=910.7; white gaps baseline/between/crossbar = (260.2, 416.3, 364.3) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/librecasloncondensed.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `LibreCaslonCondensedMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Libre Caslon Cyrillic Condensed Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
