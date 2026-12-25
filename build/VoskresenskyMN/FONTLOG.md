# FONTLOG for Voskresensky MN

Voskresensky MN is a modified version of **Voskresensky** v1.001 (https://github.com/slavonic/Voskresensky), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name; the edition is still named 'Voskresensky MN' so it never clashes with the original.

## Changelog

### 2026-12-25 - signs - Font Shuugch project

Added « », drawn from the font's own shapes by tools/signs.py (corrections in tools/signs.json).
No existing glyph, width or kerning was changed.

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `VoskresenskyMN-Regular.ttf` (from `Voskresensky-Regular.ttf`)

- U+04E8 Ө `uni04E8`: 'uni041E' merged with a bar (union): thickness 34, centre y=239, x 36..574; kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: 'uni043E' merged with a bar (union): thickness 28, centre y=231, x 38..624; kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: put together from 2 parts; kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: put together from 2 parts on 'uni0475'; kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 36.2 (= 0.79 x crossbar 46), angle 20 deg, x 124..482 (62% of the crossbar), centre lines cross the stem axis at y=186.4 and y=388.3; white gaps baseline/between/crossbar = (102.1, 163.4, 143.0) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/voskresensky.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `VoskresenskyMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Voskresensky Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
