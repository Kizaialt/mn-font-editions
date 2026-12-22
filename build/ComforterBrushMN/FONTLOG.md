# FONTLOG for Comforter Brush MN

Comforter Brush MN is a modified version of **Comforter Brush** v1.013 (https://fonts.google.com/specimen/Comforter+Brush), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name; the edition is still named 'Comforter Brush MN' so it never clashes with the original.

## Changelog

### 2026-10-13 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `ComforterBrushMN-Regular.ttf` (from `ComforterBrush-Regular.ttf`)

- U+04E8 Ө `uni04E8`: 'uni041E' + bar from uni041D crossbar: thickness 40.0, centre y=290.5, x 95..1002 (default); kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: 'uni043E' + bar from uni043D crossbar: thickness 35.7, centre y=230.0, x 128..316 (default); kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: 'V' arms raised to meet at 0.45 of its height + straight stem to the baseline (union): stem width 69, x=460; kerning: Latin `V`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `V`.
- U+04AF ү `uni04AF`: 'v' merged with a straight stem (union) from uni0440: width 45, x=114, down to y=-478; kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 49.1 (= 0.78 x crossbar 63), angle 20 deg, x 113..718 (62% of the crossbar), centre lines cross the stem axis at y=120.3 and y=355.0; white gaps baseline/between/crossbar = (114.1, 182.5, 159.7) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/comforterbrush.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `ComforterBrushMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Comforter Brush Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
