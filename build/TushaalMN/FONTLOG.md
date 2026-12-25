# FONTLOG for Tushaal MN

Tushaal MN is a modified version of **Anka/Coder** v1.100 (https://fontlibrary.org/en/font/anka-coder), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

RESERVED FONT NAME 'Anka/Coder': released as 'Tushaal MN', with every name record except the copyright notice renamed (OFL requires the copyright line be kept).

## Changelog

### 2026-12-25 - signs - Font Shuugch project

Added – —, drawn from the font's own shapes by tools/signs.py (corrections in tools/signs.json).
Embedding flag (OS/2 fsType) 8 -> 0: the licence allows embedding (tools/signs.py).
No existing glyph, width or kerning was changed.

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `TushaalMN-Regular.ttf` (from `AnkaCoder-r.ttf`)

- U+04E8 Ө `uni04E8`: 'Ocyrillic' + bar from Encyrillic crossbar: thickness 150.0, centre y=700.0, x 206..1023 (default); kerning from `Ocyrillic`; mark anchors from `Ocyrillic`.
- U+04E9 ө `uni04E9`: 'ocyrillic' + bar from encyrillic crossbar: thickness 150.0, centre y=511.5, x 206..1023 (default); kerning from `ocyrillic`; mark anchors from `ocyrillic`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `Ucyrillic`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: 'v' merged with a straight stem (union) from ercyrillic: width 150, x=616, down to y=-385; kerning from `ucyrillic`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 117.0 (= 0.78 x crossbar 150), angle 20 deg, x 316..916 (62% of the crossbar), centre lines cross the stem axis at y=367.2 and y=804.6; white gaps baseline/between/crossbar = (195.6, 312.9, 273.8) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/ankacoder.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `TushaalMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Anka/Coder Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
