# FONTLOG for Kiwi Maru MN

Kiwi Maru MN is a modified version of **Kiwi Maru** v1.100 (https://fonts.google.com/specimen/Kiwi+Maru), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name; the edition is still named 'Kiwi Maru MN' so it never clashes with the original.

## Changelog

### 2026-12-26 - further styles - Font Shuugch project

Added the further styles the original makers drew, each from its official file, with the same recipe and checks as the Regular (tools/styles_real.py, settings in tools/styles_real.json):
- Light: `KiwiMaru-Light.ttf`
- Medium: `KiwiMaru-Medium.ttf`
The Chinese, Japanese and Korean characters are left out of these styles (they are in the Regular); the files would be several megabytes each.
Line height is that of the Regular in every style. The embedding flag is 0.
The Regular file is unchanged.

### 2026-12-22 - MN 0.2 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. The original sets every Cyrillic letter one em wide, so Mongolian words fell apart. The Cyrillic letters now have proportional widths, with the side gaps of the font's own Latin. Their outlines are unchanged, only moved; all other characters are untouched.


#### `KiwiMaruMN-Regular.ttf` (from `KiwiMaru-Regular.ttf`)

- U+04E8 Ө `uni04E8`: 'uni041E' + bar from uni041D crossbar: thickness 76.0, centre y=356.5, x 94..729 (default); kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: 'uni043E' + bar from uni043D crossbar: thickness 74.0, centre y=247.0, x 89..551 (default); kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: 'v' merged with a straight stem (union) from uni0440: width 75, x=323, down to y=-256; kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 59.3 (= 0.78 x crossbar 76), angle 20 deg, x 163..524 (62% of the crossbar), centre lines cross the stem axis at y=181.5 and y=406.8; white gaps baseline/between/crossbar = (101.4, 162.2, 141.9) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/kiwimaru.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `KiwiMaruMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Kiwi Maru Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
