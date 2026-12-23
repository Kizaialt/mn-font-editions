# FONTLOG for Cupola MN

Cupola MN is a modified version of **Cupola** v1.000 (https://fontforge.org/sfds/), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name; the edition is still named 'Cupola MN' so it never clashes with the original.

## Changelog

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `CupolaMN-Regular.ttf` (from `Cupola.ttf`)

- U+04E8 Ө `uni04E8`: 'afii10032' + bar from afii10031 crossbar: thickness 30.0, centre y=348.5, x 109..729 (default); kerning from `afii10032`; mark anchors from `afii10032`.
- U+04E9 ө `uni04E9`: 'afii10080' + bar from afii10079 crossbar: thickness 30.0, centre y=257.0, x 69..499 (default); kerning from `afii10080`; mark anchors from `afii10080`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `afii10037`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: 'v' merged with a straight stem (union) from afii10082: width 34, x=261, down to y=-169; kerning from `afii10085`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 22.6 (= 0.78 x crossbar 29), angle 20 deg, x 160..493 (62% of the crossbar), centre lines cross the stem axis at y=191.8 and y=411.4; white gaps baseline/between/crossbar = (122.2, 195.5, 171.1) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/cupola.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `CupolaMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Cupola Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
