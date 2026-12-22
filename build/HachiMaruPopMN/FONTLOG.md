# FONTLOG for Hachi Maru Pop MN

Hachi Maru Pop MN is a modified version of **Hachi Maru Pop** v1.300 (https://fonts.google.com/specimen/Hachi+Maru+Pop), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name; the edition is still named 'Hachi Maru Pop MN' so it never clashes with the original.

## Changelog

### 2026-12-22 - MN 0.2 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. The original sets every Cyrillic letter one em wide, so Mongolian words fell apart. The Cyrillic letters now have proportional widths, with the side gaps of the font's own Latin. Their outlines are unchanged, only moved; all other characters are untouched.


#### `HachiMaruPopMN-Regular.ttf` (from `HachiMaruPop-Regular.ttf`)

- U+04E8 Ө `uni04E8`: 'uni041E' + bar from uni041D crossbar: thickness 64.0, centre y=323.0, x 72..777 (default); kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: 'uni043E' + bar from uni043D crossbar: thickness 64.0, centre y=224.5, x 72..619 (default); kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: 'v' merged with a straight stem (union) from uni0440: width 64, x=348, down to y=-300; kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 47.0 (= 0.78 x crossbar 60), angle 20 deg, x 183..683 (62% of the crossbar), centre lines cross the stem axis at y=138.6 and y=341.9; white gaps baseline/between/crossbar = (95.8, 153.2, 134.1) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/hachimarupop.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `HachiMaruPopMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Hachi Maru Pop Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
