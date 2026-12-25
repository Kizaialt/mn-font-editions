# FONTLOG for Boxfont Round MN

Boxfont Round MN is a modified version of **Boxfont Round** v1.000 (https://fontlibrary.org/en/font/boxfont-round), released under the CC0 1.0 public domain dedication (see LICENSE-CC0.txt). It is renamed so that it never clashes with the original.

CC0 1.0 (public domain dedication): no conditions.

## Changelog

### 2026-12-25 - signs - Font Shuugch project

Added № « » – — “ ”, drawn from the font's own shapes by tools/signs.py (corrections in tools/signs.json).
No existing glyph, width or kerning was changed.

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `BoxfontRoundMN-Regular.ttf` (from `Boxfont Round.ttf`)

- U+04E8 Ө `uni04E8`: 'uni041e' + bar from uni041d crossbar: thickness 160.0, centre y=400.0, x 120..520 (default); kerning from `uni041e`; mark anchors from `uni041e`.
- U+04E9 ө `uni04E9`: 'uni043e' + bar from uni043d crossbar: thickness 145.5, centre y=320.0, x 120..520 (default); kerning from `uni043e`; mark anchors from `uni043e`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: 'v' merged with a straight stem (union) from uni0440: width 160, x=320, down to y=-280; kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 124.8 (= 0.78 x crossbar 160), angle 20 deg, x 146..494 (62% of the crossbar), centre lines cross the stem axis at y=191.6 and y=423.6; white gaps baseline/between/crossbar = (62.0, 99.2, 86.8) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/boxfontround.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `BoxfontRoundMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Boxfont Round Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
