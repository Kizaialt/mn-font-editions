# FONTLOG for Khar Shuvuu MN

Khar Shuvuu MN is a modified version of **FoglihtenBlackPcs** v0.750 (https://www.glukfonts.pl/font.php?font=FoglihtenBlackPcs), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

RESERVED FONT NAME 'Foglihten': released as 'Khar Shuvuu MN', with every name record except the copyright notice renamed (OFL requires the copyright line be kept).

## Changelog

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `KharShuvuuMN-Regular.ttf` (from `FoglihtenBlackPcs.ttf`)

- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `afii10037`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: composite of 'y' (offset 0,0); kerning from `afii10085`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 48.6 (= 0.78 x crossbar 62), angle 20 deg, x 345..1375 (62% of the crossbar), centre lines cross the stem axis at y=338.1 and y=589.7; white gaps baseline/between/crossbar = (124.9, 199.9, 174.9) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/foglihtenblack.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `KharShuvuuMN-Regular.ttf` - static font

## Acknowledgements

Original design: the FoglihtenBlackPcs Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
