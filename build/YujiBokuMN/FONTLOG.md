# FONTLOG for Yuji Boku MN

Yuji Boku MN is a modified version of **Yuji Boku** v3.002 (https://fonts.google.com/specimen/Yuji+Boku), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name; the edition is still named 'Yuji Boku MN' so it never clashes with the original.

## Changelog

### 2026-12-22 - MN 0.2 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. The original sets every Cyrillic letter one em wide, so Mongolian words fell apart. The Cyrillic letters now have proportional widths, with the side gaps of the font's own Latin. Their outlines are unchanged, only moved; all other characters are untouched.


#### `YujiBokuMN-Regular.ttf` (from `YujiBoku-Regular.ttf`)

Italic: new outlines constructed upright and re-slanted by 13.3 deg (the font's own slant).

- U+04E8 Ө `uni04E8`: 'Ocy' + bar from Ency crossbar: thickness 52.0, centre y=349.5, x 102..568 (default); kerning from `Ocy`; mark anchors from `Ocy`.
- U+04E9 ө `uni04E9`: 'ocy' + bar from ency crossbar: thickness 41.3, centre y=260.4, x 110..436 (default); kerning from `ocy`; mark anchors from `ocy`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `Ucy`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: 'v' merged with a straight stem (union) from ercy: width 84, x=270, down to y=-190; kerning from `ucy`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 63.2 (= 0.78 x crossbar 81), angle 20 deg, x 60..553 (62% of the crossbar), centre lines cross the stem axis at y=183.2 and y=348.8; white gaps baseline/between/crossbar = (61.4, 98.3, 86.0) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/yujiboku.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `YujiBokuMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Yuji Boku Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
