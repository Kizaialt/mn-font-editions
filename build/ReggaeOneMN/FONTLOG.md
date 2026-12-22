# FONTLOG for Reggae One MN

Reggae One MN is a modified version of **Reggae One** v1.100 (https://fonts.google.com/specimen/Reggae+One), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name; the edition is still named 'Reggae One MN' so it never clashes with the original.

## Changelog

### 2026-12-22 - MN 0.2 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. The original sets every Cyrillic letter one em wide, so Mongolian words fell apart. The Cyrillic letters now have proportional widths, with the side gaps of the font's own Latin. Their outlines are unchanged, only moved; all other characters are untouched.


#### `ReggaeOneMN-Regular.ttf` (from `ReggaeOne-Regular.ttf`)

- U+04E8 Ө `uni04E8`: 'uni041E' + bar from uni041D crossbar: thickness 85.7, centre y=390.5, x 129..686 (default); kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: 'uni043E' + bar from uni043D crossbar: thickness 76.9, centre y=279.0, x 116..546 (default); kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: 'v' outline with a straight stem and 'uni0440''s terminal: stem width 121.6 ('uni0440' 121.6, deslanted), down to y=-212.0; outer arm edges extended to meet a stem of 'uni0440''s width at y=-27.4; kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 98.9 (= 0.78 x crossbar 127), angle 20 deg, x 124..508 (62% of the crossbar), centre lines cross the stem axis at y=198.1 and y=424.4; white gaps baseline/between/crossbar = (75.6, 121.0, 105.9) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/reggaeone.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `ReggaeOneMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Reggae One Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
