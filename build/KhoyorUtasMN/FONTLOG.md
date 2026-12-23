# FONTLOG for Khoyor Utas MN

Khoyor Utas MN is a modified version of **ZnikomitNo25** v0.560 (https://www.glukfonts.pl/font.php?font=ZnikomitNo25), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

RESERVED FONT NAME 'Znikomit': released as 'Khoyor Utas MN', with every name record except the copyright notice renamed (OFL requires the copyright line be kept).

## Changelog

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `KhoyorUtasMN-Regular.ttf` (from `ZnikomitNo25.ttf`)

- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `afii10037`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: 'v' merged with a straight stem (union) from afii10082: width 25, x=615, down to y=-480; kerning from `afii10085`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 15.6 (= 0.78 x crossbar 20), angle 20 deg, x 267..1048 (62% of the crossbar), centre lines cross the stem axis at y=446.1 and y=935.7; white gaps baseline/between/crossbar = (295.6, 473.0, 413.9) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/znikomit25.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `KhoyorUtasMN-Regular.ttf` - static font

## Acknowledgements

Original design: the ZnikomitNo25 Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
