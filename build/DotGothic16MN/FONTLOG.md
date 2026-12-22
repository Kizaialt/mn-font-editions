# FONTLOG for DotGothic16 MN

DotGothic16 MN is a modified version of **DotGothic16** v1.100 (https://fonts.google.com/specimen/DotGothic16), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name; the edition is still named 'DotGothic16 MN' so it never clashes with the original.

## Changelog

### 2026-12-22 - MN 0.2 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. The original sets every Cyrillic letter one em wide, so Mongolian words fell apart. The Cyrillic letters now have proportional widths, with the side gaps of the font's own Latin. Their outlines are unchanged, only moved; all other characters are untouched.


#### `DotGothic16MN-Regular.ttf` (from `DotGothic16-Regular.ttf`)

- U+04E8 Ө `uni04E8`: 'uni041E' + bar from uni041D crossbar: thickness 73.0, centre y=379.5, x 98..778 (default); kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: 'uni043E' + bar from uni043D crossbar: thickness 73.0, centre y=256.0, x 128..622 (default); kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: 'v' outline with a straight stem and 'uni0440''s terminal: stem width 73.0 ('uni0440' 73.0, deslanted), down to y=-90.0; stem hangs straight down from the v's own bottom corners (curved arms); kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 56.9 (= 0.78 x crossbar 73), angle 20 deg, x 113..388 (62% of the crossbar), centre lines cross the stem axis at y=167.3 and y=411.7; white gaps baseline/between/crossbar = (114.9, 183.8, 160.9) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/dotgothic16.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `DotGothic16MN-Regular.ttf` - static font

## Acknowledgements

Original design: the DotGothic16 Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
