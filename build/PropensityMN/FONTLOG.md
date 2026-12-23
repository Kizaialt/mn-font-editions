# FONTLOG for Propensity MN

Propensity MN is a modified version of **Propensity** v1.100 (https://github.com/propensive/propensity), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name; the edition is still named 'Propensity MN' so it never clashes with the original.

## Changelog

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `PropensityMN-Regular.ttf` (from `Propensity-Regular.ttf`)

- U+04E8 Ө `uni04E8`: 'uni041E' + bar from uni041D crossbar: thickness 94.3, centre y=713.5, x 189..1462 (default); kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: 'uni043E' + bar from uni043D crossbar: thickness 75.4, centre y=512.0, x 171..1060 (default); kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: 'v' merged with a straight stem (union) from uni0440: width 178, x=487, down to y=-512; kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 82.0 (= 0.78 x crossbar 105), angle 20 deg, x 232..990 (62% of the crossbar), centre lines cross the stem axis at y=401.5 and y=840.6; white gaps baseline/between/crossbar = (219.9, 351.8, 307.8) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/propensity.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `PropensityMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Propensity Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
