# FONTLOG for Tangba MN

Tangba MN is a modified version of **Tangba16 Bold** v0.000 (https://github.com/MonadABXY/tangba-font), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name; the edition is still named 'Tangba MN' so it never clashes with the original.

## Changelog

### 2026-12-23 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `TangbaMN-Regular.ttf` (from `Tangba16-Bold.ttf`)

- U+04E8 Ө `uni04E8`: set on the font's pixel grid (100 units), 11 rows from y=1200; kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: set on the font's pixel grid (100 units), 8 rows from y=900; kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: set on the font's pixel grid (100 units), 11 rows from y=1200; kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: set on the font's pixel grid (100 units), 10 rows from y=900; kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: set on the font's pixel grid (100 units), 11 rows from y=1200; kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/tangba16b.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `TangbaMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Tangba16 Bold Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
