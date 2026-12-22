# FONTLOG for Child Fun Sans MN

Child Fun Sans MN is a modified version of **Child Fun Sans** v1.300 (https://github.com/Des-Magmeta/ChildFunSans-Code), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name; the edition is still named 'Child Fun Sans MN' so it never clashes with the original.

## Changelog

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `ChildFunSansMN-Regular.ttf` (from `ChildFunSans-Regular.ttf`)

- U+04E8 Ө `uni04E8`: 'O-cyrl' + bar from En-cyrl crossbar: thickness 85.4, centre y=341.5, x 143..595 (default); kerning from `O-cyrl`; mark anchors from `O-cyrl`.
- U+04E9 ө `uni04E9`: 'o-cyrl' + bar from en-cyrl crossbar: thickness 82.9, centre y=241.0, x 117..418 (default); kerning from `o-cyrl`; mark anchors from `o-cyrl`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `U-cyrl`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: 'v' merged with a straight stem (union) from er-cyrl: width 87, x=272, down to y=-119; kerning from `u-cyrl`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 65.6 (= 0.78 x crossbar 84), angle 20 deg, x 150..535 (62% of the crossbar), centre lines cross the stem axis at y=167.8 and y=378.1; white gaps baseline/between/crossbar = (87.8, 140.5, 122.9) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/childfunsans.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `ChildFunSansMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Child Fun Sans Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
