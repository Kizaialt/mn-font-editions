# FONTLOG for Pattaya MN

Pattaya MN is a modified version of **Pattaya** v2.001 (https://fonts.google.com/specimen/Pattaya), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name; the edition is still named 'Pattaya MN' so it never clashes with the original.

## Changelog

### 2026-10-13 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `PattayaMN-Regular.ttf` (from `Pattaya-Regular.ttf`)

- U+04E8 Ө `uni04E8`: 'uni041E' merged with a bar (union): thickness 152, centre y=762, x 287..1288; kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: 'uni043E' merged with a bar (union): thickness 122, centre y=517, x 26..752; kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: 'v' merged with a straight stem (union) from uni0440: width 293, x=245, down to y=-512; kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 236.4 (= 0.65 x crossbar 365), angle 20 deg, x 98..1004 (62% of the crossbar), centre lines cross the stem axis at y=340.9 and y=673.0; white gaps baseline/between/crossbar = (50.3, 80.5, 70.4) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/pattaya.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `PattayaMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Pattaya Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
