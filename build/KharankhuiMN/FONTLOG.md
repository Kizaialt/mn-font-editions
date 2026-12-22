# FONTLOG for Kharankhui MN

Kharankhui MN is a modified version of **Through The Black** v0.900 (https://fontlibrary.org/en/font/through-the-black), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

RESERVED FONT NAME 'Through The Black': released as 'Kharankhui MN', with every name record except the copyright notice renamed (OFL requires the copyright line be kept).

## Changelog

### 2026-10-13 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `KharankhuiMN-Regular.ttf` (from `ThroughTheBlack.ttf`)

Italic: new outlines constructed upright and re-slanted by 2.3 deg (the font's own slant).

- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: 'v' merged with a straight stem (union) from uni0440: width 82, x=312, down to y=-125; kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 90.3 (= 0.46 x crossbar 198), angle 15 deg, x 162..387 (62% of the crossbar), centre lines cross the stem axis at y=199.6 and y=322.9; white gaps baseline/between/crossbar = (18.7, 29.9, 26.2) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/throughtheblack.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `KharankhuiMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Through The Black Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
