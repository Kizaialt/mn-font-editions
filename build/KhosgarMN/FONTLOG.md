# FONTLOG for Khosgar MN

Khosgar MN is a modified version of **Ambidexter** v1.000 (https://github.com/egaindahouse/Ambidexter), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

RESERVED FONT NAME 'Ambidexter': released as 'Khosgar MN', with every name record except the copyright notice renamed (OFL requires the copyright line be kept).

## Changelog

### 2026-12-25 - signs - Font Shuugch project

Added №, drawn from the font's own shapes by tools/signs.py (corrections in tools/signs.json).
No existing glyph, width or kerning was changed.

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `KhosgarMN-Regular.ttf` (from `Ambidexter_Regular.ttf`)

- U+04E8 Ө `uni04E8`: 'uni041E' merged with a bar (union): thickness 134, centre y=350, x 36..623; kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: 'uni043E' merged with a bar (union): thickness 124, centre y=250, x 36..456; kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: 'V' arms raised to meet at 0.45 of its height + straight stem to the baseline (union): stem width 125, x=313; kerning: Latin `V`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `V`.
- U+04AF ү `uni04AF`: 'v' merged with a straight stem (union) from uni0440: width 100, x=241, down to y=-285; kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 42.5 (= 0.77 x crossbar 55), angle 20 deg, x 183..641 (62% of the crossbar), centre lines cross the stem axis at y=208.3 and y=417.1; white gaps baseline/between/crossbar = (102.2, 163.5, 143.1) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/ambidexter.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `KhosgarMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Ambidexter Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
