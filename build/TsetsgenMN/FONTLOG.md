# FONTLOG for Tsetsgen MN

Tsetsgen MN is a modified version of **Loranthus** v1.000 (https://github.com/mklaabs/loranthus-font), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

RESERVED FONT NAME 'Loranthus': released as 'Tsetsgen MN', with every name record except the copyright notice renamed (OFL requires the copyright line be kept).

## Changelog

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `TsetsgenMN-Regular.ttf` (from `Loranthus.ttf`)

- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `U-cyrl`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: 'v' merged with a straight stem (union) from er-cyrl: width 99, x=254, down to y=-315; kerning from `u-cyrl`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 74.4 (= 0.78 x crossbar 96), angle 20 deg, x 116..453 (62% of the crossbar), centre lines cross the stem axis at y=180.6 and y=417.4; white gaps baseline/between/crossbar = (98.5, 157.6, 137.9) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/loranthus.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `TsetsgenMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Loranthus Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
