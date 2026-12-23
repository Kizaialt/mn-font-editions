# FONTLOG for Shidet MN

Shidet MN is a modified version of **Cafe24 Supermagic** v1.000 (https://fonts.cafe24.com/), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name in the licence, but the original's name is a trademark of Cafe24: released as 'Shidet MN'.

## Changelog

### 2026-12-23 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `ShidetMN-Regular.ttf` (from `supermagic.ttf`)

Italic: new outlines constructed upright and re-slanted by -1.4 deg (the font's own slant).

- U+04E8 Ө `uni04E8`: 'uni041E' + bar from uni041D crossbar: thickness 51.0, centre y=314.5, x 123..537 (default); kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: 'uni043E' + bar from uni043D crossbar: thickness 50.5, centre y=180.5, x 124..477 (default); kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: put together from 1 parts; kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 42.2 (= 0.78 x crossbar 54), angle 20 deg, x 144..489 (62% of the crossbar), centre lines cross the stem axis at y=133.0 and y=377.3; white gaps baseline/between/crossbar = (124.6, 199.4, 174.5) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/supermagic.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `ShidetMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Cafe24 Supermagic Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
