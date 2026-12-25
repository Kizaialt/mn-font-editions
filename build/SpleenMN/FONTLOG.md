# FONTLOG for Spleen MN

Spleen MN is a modified version of **Spleen 16x32** v2.300 (https://github.com/fcambus/spleen), released under the BSD 2-Clause License (see LICENSE-BSD.txt). It is renamed so that it never clashes with the original.

BSD 2-Clause License: free to use, change and share; keep the copyright notice.

## Changelog

### 2026-12-25 - signs - Font Shuugch project

Added №, drawn from the font's own shapes by tools/signs.py (corrections in tools/signs.json).
No existing glyph, width or kerning was changed.

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `SpleenMN-Regular.ttf` (from `spleen-16x32.ttf`)

Contour direction: the original's outlines of `CYRILLIC.17`, `CYRILLIC.18`, `CYRILLIC.23`, `CYRILLIC.49`, `CYRILLIC.50`, `CYRILLIC.52`, `LATIN.19`, `LATIN.47` run counter-clockwise (PostScript order); the new glyphs are built in TrueType order (clockwise outer contours), the original glyphs are left as they are.

- U+04E8 Ө `uni04E8`: 'CYRILLIC.18' + bar from CYRILLIC.17 crossbar: thickness 64.0, centre y=320.0, x 96..416 (default); kerning from `CYRILLIC.18`; mark anchors from `CYRILLIC.18`.
- U+04E9 ө `uni04E9`: 'CYRILLIC.50' + bar from CYRILLIC.49 crossbar: thickness 64.0, centre y=224.0, x 96..416 (default); kerning from `CYRILLIC.50`; mark anchors from `CYRILLIC.50`.
- U+04AE Ү `uni04AE`: put together from 2 parts; kerning: Latin `LATIN.24`'s values via the Latin look-alike of each partner, other partners from `CYRILLIC.23`; mark anchors from `LATIN.24`.
- U+04AF ү `uni04AF`: 'LATIN.47' merged with a straight stem (union) from CYRILLIC.52: width 64, x=256, down to y=-192; kerning from `CYRILLIC.55`; mark anchors from `LATIN.47`.
- U+20AE ₮ `uni20AE`: 'LATIN.19' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 49.9 (= 0.78 x crossbar 64), angle 20 deg, x 117..395 (62% of the crossbar), centre lines cross the stem axis at y=169.3 and y=369.9; white gaps baseline/between/crossbar = (92.2, 147.5, 129.0) (default); kerning: `LATIN.19`'s values against digits and punctuation only (capped: DIGIT.4).

## Method

tools/build_mn.py with tools/families/spleen.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `SpleenMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Spleen 16x32 Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
