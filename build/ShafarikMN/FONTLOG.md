# FONTLOG for Shafarik MN

Shafarik MN is a modified version of **Shafarik** v1.002 (https://fonts.google.com/specimen/Shafarik), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name; the edition is still named 'Shafarik MN' so it never clashes with the original.

## Changelog

### 2026-12-25 - signs - Font Shuugch project

Added №, drawn from the font's own shapes by tools/signs.py (corrections in tools/signs.json).
No existing glyph, width or kerning was changed.

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `ShafarikMN-Regular.ttf` (from `Shafarik-Regular.ttf`)

- U+04E8 Ө `uni04E8`: 'afii10032' merged with a bar (union): thickness 156, centre y=328, x 55..520; kerning from `afii10032`; mark anchors from `afii10032`.
- U+04E9 ө `uni04E9`: 'afii10080' merged with a bar (union): thickness 86, centre y=228, x 47..418; kerning from `afii10080`; mark anchors from `afii10080`.
- U+04AE Ү `uni04AE`: 'afii10148' arms raised to meet at 0.45 of its height + straight stem to the baseline (union): stem width 130, x=291; kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `afii10037`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: 'afii10196' merged with a straight stem (union) from afii10082: width 92, x=186, down to y=-271; kerning from `afii10085`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 30.1 (= 0.77 x crossbar 39), angle 20 deg, x 136..488 (62% of the crossbar), centre lines cross the stem axis at y=184.9 and y=384.6; white gaps baseline/between/crossbar = (104.8, 167.7, 146.8) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/shafarik.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `ShafarikMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Shafarik Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
