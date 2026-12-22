# FONTLOG for Yomogi MN

Yomogi MN is a modified version of **Yomogi** v3.206 (https://fonts.google.com/specimen/Yomogi), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name; the edition is still named 'Yomogi MN' so it never clashes with the original.

## Changelog

### 2026-12-22 - MN 0.2 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. The original sets every Cyrillic letter one em wide, so Mongolian words fell apart. The Cyrillic letters now have proportional widths, with the side gaps of the font's own Latin. Their outlines are unchanged, only moved; all other characters are untouched.


#### `YomogiMN-Regular.ttf` (from `Yomogi-Regular.ttf`)

- U+04E8 Ө `uni04E8`: 'uni041E' + bar from uni041D crossbar: thickness 47.0, centre y=384.5, x 80..633 (default); kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: 'uni043E' + bar from uni043D crossbar: thickness 46.0, centre y=276.5, x 73..504 (default); kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: 'v' merged with a straight stem (union) from uni0440: width 50, x=241, down to y=-129; kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 39.3 (= 0.79 x crossbar 50), angle 20 deg, x 116..389 (62% of the crossbar), centre lines cross the stem axis at y=203.8 and y=436.8; white gaps baseline/between/crossbar = (119.5, 191.2, 167.3) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/yomogi.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `YomogiMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Yomogi Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
