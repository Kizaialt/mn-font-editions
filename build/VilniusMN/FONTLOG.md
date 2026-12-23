# FONTLOG for Vilnius MN

Vilnius MN is a modified version of **Vilnius** v1.001 (https://github.com/slavonic/Vilnius), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name; the edition is still named 'Vilnius MN' so it never clashes with the original.

## Changelog

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `VilniusMN-Regular.ttf` (from `Vilnius-Regular.ttf`)

- U+04E8 Ө `uni04E8`: 'uni041E' merged with a bar (union): thickness 29, centre y=32, x 70..576; kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: 'uni043E' merged with a bar (union): thickness 31, centre y=220, x 54..436; kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: put together from 2 parts; kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: put together from 2 parts on 'uni0475'; kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 30.1 (= 0.77 x crossbar 39), angle 20 deg, x 136..488 (62% of the crossbar), centre lines cross the stem axis at y=184.9 and y=384.6; white gaps baseline/between/crossbar = (104.8, 167.7, 146.8) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/vilnius.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `VilniusMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Vilnius Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
