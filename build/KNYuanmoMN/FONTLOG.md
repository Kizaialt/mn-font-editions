# FONTLOG for KN Yuanmo MN

KN Yuanmo MN is a modified version of **KN Yuanmo SC** v0.074 (https://github.com/maoken-fonts/KNYuanmo), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name; the edition is still named 'KN Yuanmo MN' so it never clashes with the original.

## Changelog

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `KNYuanmoMN-Regular.ttf` (from `KNYuanmo-Regular.ttf`)

- U+04E8 Ө `uni04E8`: 'u041E' + bar from u041D crossbar: thickness 175.9, centre y=332.0, x 172..654 (default); kerning from `u041E`; mark anchors from `u041E`.
- U+04E9 ө `uni04E9`: 'u043E' + bar from u043D crossbar: thickness 96.8, centre y=241.0, x 162..544 (default); kerning from `u043E`; mark anchors from `u043E`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `u0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: 'v' merged with a straight stem (union) from u0440: width 231, x=354, down to y=-247; kerning from `u0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 149.0 (= 0.67 x crossbar 223), angle 20 deg, x 136..522 (62% of the crossbar), centre lines cross the stem axis at y=140.0 and y=349.3; white gaps baseline/between/crossbar = (31.7, 50.7, 44.4) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/knyuanmo.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `KNYuanmoMN-Regular.ttf` - static font

## Acknowledgements

Original design: the KN Yuanmo SC Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
