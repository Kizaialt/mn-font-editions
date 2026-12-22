# FONTLOG for Stick MN

Stick MN is a modified version of **Stick** v1.100 (https://fonts.google.com/specimen/Stick), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name; the edition is still named 'Stick MN' so it never clashes with the original.

## Changelog

### 2026-12-22 - MN 0.2 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. The original sets every Cyrillic letter one em wide, so Mongolian words fell apart. The Cyrillic letters now have proportional widths, with the side gaps of the font's own Latin. Their outlines are unchanged, only moved; all other characters are untouched.


#### `StickMN-Regular.ttf` (from `Stick-Regular.ttf`)

- U+04E8 Ө `uni04E8`: 'uni041E' + bar from uni041D crossbar: thickness 85.4, centre y=341.5, x 152..604 (default); kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: 'uni043E' + bar from uni043D crossbar: thickness 82.9, centre y=241.0, x 126..427 (default); kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: 'v' outline with a straight stem and 'uni0440''s terminal: stem width 86.2 ('uni0440' 87.1, deslanted), down to y=-119.0; outer arm edges extended to meet a stem of 'uni0440''s width at y=-29.8; stem widened where the join would sit deeper than 0.25 x descender; kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 65.6 (= 0.78 x crossbar 84), angle 20 deg, x 150..535 (62% of the crossbar), centre lines cross the stem axis at y=167.8 and y=378.1; white gaps baseline/between/crossbar = (87.8, 140.5, 122.9) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/stick.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `StickMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Stick Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
